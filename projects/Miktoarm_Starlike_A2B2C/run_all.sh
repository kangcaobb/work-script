#!/bin/bash
echo "🚀 正在启动后台计算集群..."

nohup python opt_scft.py tasks_test_1.json >> log_1.out 2>&1 &
echo "✅ 进程 1 (tasks_1) 已启动 | 它的 PID 是: $! | 日志: log_1.out"

sleep 10

nohup python opt_scft.py tasks_test_2.json >> log_2.out 2>&1 &
echo "✅ 进程 2 (tasks_2) 已启动 | 它的 PID 是: $! | 日志: log_2.out"

sleep 10

nohup python opt_scft.py tasks_test_3.json >> log_3.out 2>&1 &
echo "✅ 进程 3 (tasks_3) 已启动 | 它的 PID 是: $! | 日志: log_3.out"

sleep 10

nohup python opt_scft.py tasks_test_4.json >> log_4.out 2>&1 &
echo "✅ 进程 4 (tasks_4) 已启动 | 它的 PID 是: $! | 日志: log_4.out"

