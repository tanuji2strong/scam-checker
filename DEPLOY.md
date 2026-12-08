# Deploy: Render (app) + TiDB Cloud (database)

Type keys and passwords only into these two websites. Never commit them or paste them into a chat.

## 1. Database (TiDB Cloud)

1. Sign up at <https://tidbcloud.com> and create a **Starter** instance in Singapore.
2. Open **Connect**. Note the host and the user name (it looks like `abc123.root`). Generate a password and save it; it is shown once.
3. Open the SQL editor, run `CREATE DATABASE scamchecker;` then `USE scamchecker;` then the contents of `schema.sql`.
4. Create a user for the app that can only read and add rows. Replace `abc123` with your prefix and choose a long new password:

   ```sql
   CREATE USER 'abc123.app'@'%' IDENTIFIED BY 'choose-a-long-password';
   GRANT SELECT, INSERT ON scamchecker.checks TO 'abc123.app'@'%';
   ```

## 2. App (Render)

1. Make a new Groq key at <https://console.groq.com/keys>.
2. Sign up at <https://render.com> with GitHub.
3. **New > Blueprint**, choose this repo. Render reads `render.yaml`.
4. Fill in `GROQ_API_KEY`, `DB_HOST`, then `DB_USER` and `DB_PASSWORD` of the `.app` user (not `root`).

## 3. Check it works

Open the Render URL and check one message. The card should show `判斷方式：llm` and a record number.

| You see | Look at |
|---|---|
| `判斷方式：keyword` | `GROQ_API_KEY`, then the Render logs |
| `這次沒有儲存` | `DB_*` values, then the Render logs |
| First visit takes about a minute | Normal: the free service sleeps after 15 idle minutes |
