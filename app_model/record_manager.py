from app_model.records import (
    get_all_records,
    count_records,
    search_records,
    add_record,
    update_record,
    delete_record
)


class RecordManager:
    def __init__(self, conn):
        self.conn = conn

    def get_all(self):
        return get_all_records(self.conn)

    def count(self):
        return count_records(self.conn)

    def search(self, column, search_text):
        return search_records(self.conn, column, search_text)

    def add(self, values):
        return add_record(self.conn, values)

    def update(self, row_id, column, new_value):
        return update_record(self.conn, row_id, column, new_value)

    def delete(self, row_id):
        return delete_record(self.conn, row_id)