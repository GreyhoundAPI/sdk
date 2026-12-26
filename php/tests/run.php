<?php
// Run with: php tests/run.php   (no key and no network needed)

require __DIR__ . '/../src/ApiException.php';
require __DIR__ . '/../src/Client.php';

use GreyhoundApi\ApiException;
use GreyhoundApi\Client;

$dir = sys_get_temp_dir() . '/gapi-php-' . getmypid();
mkdir($dir);
file_put_contents($dir . '/router.php', '<?php
$d = __DIR__;
file_put_contents("$d/seen", json_encode(["uri" => $_SERVER["REQUEST_URI"], "key" => $_SERVER["HTTP_X_API_KEY"] ?? "", "ua" => $_SERVER["HTTP_USER_AGENT"] ?? ""]) . "\n", FILE_APPEND);
$plan = is_file("$d/plan") ? json_decode(file_get_contents("$d/plan"), true) : [];
$next = $plan ? array_shift($plan) : [200, [], "{\"meta\":{},\"data\":[]}"];
file_put_contents("$d/plan", json_encode($plan));
http_response_code($next[0]);
foreach ($next[1] as $k => $v) { header("$k: $v"); }
echo $next[2];');

$sock = stream_socket_server('tcp://127.0.0.1:0');
$port = (int) substr(strrchr(stream_socket_get_name($sock, false), ':'), 1);
fclose($sock);
$null = ['file', $dir . '/log', 'a'];
$srv = proc_open([PHP_BINARY, '-S', '127.0.0.1:' . $port, $dir . '/router.php'], [1 => $null, 2 => $null], $pipes);
register_shutdown_function(function () use ($srv, $dir) {
    proc_terminate($srv);
    array_map('unlink', glob($dir . '/*'));
    rmdir($dir);
});
for ($i = 0; $i < 100 && !@fsockopen('127.0.0.1', $port); $i++) {
    usleep(50000);
}

$plan = function (array $answers) use ($dir) { file_put_contents("$dir/plan", json_encode($answers)); @unlink("$dir/seen"); };
$seen = function () use ($dir) { return array_map(function ($l) { return json_decode($l, true); }, file("$dir/seen", FILE_IGNORE_NEW_LINES)); };
$bad = 0;
$is = function (string $what, $want, $got) use (&$bad) {
    $ok = $want === $got;
    $bad += $ok ? 0 : 1;
    echo $ok ? 'ok    ' : 'FAIL  ', $what, $ok ? '' : ': wanted ' . json_encode($want) . ', got ' . json_encode($got), "\n";
};
$fails = function (callable $f): ?ApiException { try { $f(); } catch (ApiException $e) { return $e; } return null; };
$opts = ['base_url' => "http://127.0.0.1:$port/v1", 'timeout' => 5];
$gapi = new Client('k', $opts);

// every method reaches its documented path
$plan([]);
$wrong = [];
$n = 0;
foreach ((new ReflectionClass(Client::class))->getMethods(ReflectionMethod::IS_PUBLIC) as $m) {
    if (!preg_match('~\* GET (/\S+)~', (string) $m->getDocComment(), $doc)) {
        continue;
    }
    $args = [];
    foreach ($m->getParameters() as $p) {
        if (!$p->isOptional()) {
            $args[] = $p->getName() === 'params' ? [] : 7;
        }
    }
    $m->invokeArgs($gapi, $args);
    $all = $seen();
    if (end($all)['uri'] !== '/v1' . preg_replace('~\{\w+\}~', '7', $doc[1])) {
        $wrong[] = $m->getName();
    }
    $n++;
}
$is('69 methods, each on its own path', [69, []], [$n, $wrong]);
$is('sends the key and says what it is', ['k', 'greyhoundapi-php/' . Client::VERSION], [$seen()[0]['key'], $seen()[0]['ua']]);

$plan([]);
$gapi->races(['ids' => [1, 2], 'is_handicap' => true, 'region' => null, 'date_from' => new DateTimeImmutable('2026-12-01')]);
$gapi->latestResults(['since' => new DateTimeImmutable('2026-12-24T17:00:00+07:00')]);
$is('filters', ['/v1/races?ids=1-2&is_handicap=true&date_from=2026-12-01', '/v1/results/latest?since=2026-12-24T10%3A00%3A00Z'], array_column($seen(), 'uri'));

foreach (['a method' => [$gapi, 'races'], 'a function' => function ($p) use ($gapi) { return $gapi->dogForm(9, $p); }, 'a path' => '/races'] as $what => $ask) {
    $plan([[200, [], '{"meta":{"next_cursor":"b"},"data":[1,2]}'], [200, [], '{"meta":{"next_cursor":null},"data":[3]}']]);
    $got = iterator_to_array($gapi->paginate($ask, ['limit' => 2]));
    $is('pages through ' . $what, [[1, 2, 3], true], [$got, strpos($seen()[1]['uri'], 'cursor=b') !== false && strpos($seen()[1]['uri'], 'limit=2') !== false]);
}

$plan([[404, ['X-Request-Id' => 'req_1'], '{"error":{"code":"not_found","message":"No such race"}}']]);
$e = $fails(function () use ($gapi) { $gapi->race(1); });
$is('an error carries its details', [404, 'not_found', 'req_1', 'No such race'], [$e->status, $e->code, $e->requestId, $e->getMessage()]);

$plan([[429, ['Retry-After' => '0'], '{"error":{"code":"rate_limited"}}']]);
$gapi->status();
$is('waits out the minute limit', 2, count($seen()));
$plan([[429, ['Retry-After' => '0'], '{"error":{"code":"quota_exceeded"}}']]);
$e = $fails(function () use ($gapi) { $gapi->status(); });
$is('never retries a used-up quota', ['quota_exceeded', 1], [$e->code, count($seen())]);
$plan([[502, [], '<html>'], [503, [], '']]);
$gapi->status();
$is('retries a 5xx', 3, count($seen()));
$e = $fails(function () { (new Client('k', ['base_url' => 'http://127.0.0.1:1', 'max_retries' => 0]))->status(); });
$is('says when nothing answered', [null, 'network_error'], [$e->status, $e->code]);
$plan([[200, ['X-RateLimit-Limit' => '120', 'X-RateLimit-Remaining' => '119', 'X-RateLimit-Reset' => 'soon'], '{"meta":{},"data":[]}']]);
$gapi->status();
$is('keeps the allowance', ['limit' => 120, 'remaining' => 119, 'reset' => 'soon'], $gapi->rateLimit());

echo $bad ? "$bad failed\n" : "all right\n";
exit($bad ? 1 : 0);
