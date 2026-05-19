
import aiosqlite

DB = "bloom.db"

async def init_db():
    async with aiosqlite.connect(DB) as db:
        await db.execute('''
        CREATE TABLE IF NOT EXISTS players(
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            faction TEXT DEFAULT 'WANDERER',
            level INTEGER DEFAULT 1,
            exp INTEGER DEFAULT 0,
            coins INTEGER DEFAULT 100,
            hp INTEGER DEFAULT 100,
            energy INTEGER DEFAULT 100
        )
        ''')
        await db.commit()

async def create_player(user_id, username):
    async with aiosqlite.connect(DB) as db:
        await db.execute(
            "INSERT OR IGNORE INTO players(user_id, username) VALUES(?, ?)",
            (user_id, username)
        )
        await db.commit()

async def get_player(user_id):
    async with aiosqlite.connect(DB) as db:
        cur = await db.execute(
            "SELECT * FROM players WHERE user_id=?",
            (user_id,)
        )
        return await cur.fetchone()

async def reward(user_id, coins, exp):
    async with aiosqlite.connect(DB) as db:
        await db.execute(
            "UPDATE players SET coins = coins + ?, exp = exp + ? WHERE user_id=?",
            (coins, exp, user_id)
        )
        await db.commit()
