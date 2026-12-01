import pymssql
import datetime

from get_db_connection import get_db_connection
def schedule_gameDate: str, gameStartTime: str, stadiumID: int, homeTeamID: int, awayTeamID: int):
    connection = get_db_connection()
    cursor = connection.cursor(as_dict=True)

    #Fetch all teams in the specified conference
    cursor.execute("execute proScheduleGame @homeTeamID = %s, @awayTeamID = %s, @gameDate = %s, @gameStartTime = %s, @stadiumID = %s, @gameID = %s output, @message = %s output), (homeTeamID, awayTeamID, gameDate, gameStartTime, stadiumID, gameID, message))

    create or alter procedure procScheduleGame
    (
        @gameStartTime time, @stadiumID int, @gameID int output, @message nvarchar(1000) output
    )
