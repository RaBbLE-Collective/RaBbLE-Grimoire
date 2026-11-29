cd /home/rabble/RaBbLE-Collective/RaBbLE-sCoRE/server
D=$(mktemp -d); LOG=$D/srv.log
env -u DATABASE_URL -u DATABASE_URL_UNPOOLED DATA_DIR=$D JWT_SECRET=smoketest-secret-0123456789abcdef0123456789 AUTH_LINK_BASE=http://x/auth ../.venv/bin/python -m uvicorn main:app --host 127.0.0.1 --port 8765 >$LOG 2>&1 &  # gitleaks:allow (throwaway test secret)
PID=$!; echo pid $PID; sleep 8
B=http://127.0.0.1:8765/api/v1/auth; CJ=$D/cj
c(){ curl -s -w ' [%{http_code}]\n' -H 'content-type: application/json' "$@" | sed -E 's/"[A-Za-z0-9_.-]{40,}"/"<jwt>"/g' | cut -c1-220; }
tok(){ grep -o 'token=[A-Za-z0-9_-]*' $LOG | tail -1 | cut -d= -f2; }
echo SIGNUP; c -X POST $B/signup -d '{"username":"smoker","email":"smoke@example.com","password":"correct-horse-battery-9"}'
sleep 1; TOK=$(tok); echo "verify token captured: ${#TOK} chars"; grep -c "mail:console" $LOG
echo LOGIN-before-verify; c -X POST $B/login -d '{"identifier":"smoker","password":"correct-horse-battery-9"}'
echo VERIFY; c -X POST $B/verify-email -d "{\"token\":\"$TOK\"}"
echo LOGIN; c -c $CJ -X POST $B/login -d '{"identifier":"smoker","password":"correct-horse-battery-9"}'
echo cookie-lines: $(grep -c rabble_refresh $CJ); cp $CJ $D/cj0
echo REFRESH; c -b $CJ -c $CJ -X POST $B/refresh
echo REPLAY-OLD-COOKIE; c -b $D/cj0 -X POST $B/refresh
cp $CJ $D/cj1
echo FORGOT; c -X POST $B/forgot-password -d '{"email":"smoke@example.com"}'
sleep 1; RT=$(tok); [ "$RT" != "$TOK" ] && echo "reset token captured ${#RT}"
echo RESET; c -X POST $B/reset-password -d "{\"token\":\"$RT\",\"new_password\":\"new-correct-horse-77\"}"
echo REFRESH-pre-reset-cookie; c -b $D/cj1 -X POST $B/refresh
echo LOGIN-old-pw; c -X POST $B/login -d '{"identifier":"smoker","password":"correct-horse-battery-9"}'
echo LOGIN-new-pw; c -X POST $B/login -d '{"identifier":"smoker","password":"new-correct-horse-77"}'
kill $PID; sleep 2; kill -0 $PID 2>/dev/null && echo STILL-ALIVE || echo server-stopped
grep -i "traceback\|error" $LOG | head -3; rm -rf $D
