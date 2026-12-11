'''Pagination and filtering are common features in web applications that allow users to navigate through 
large datasets and refine their search results. In this code snippet, we will implement a simple pagination 
and filtering system using Python.
The code defines a function `paginate_and_filter` that takes a list of items, a page number, a page size, 
and an optional filter function. It filters the items based on the provided filter function (if any) and 
then paginates the filtered results according to the specified page number and page size. 
The function returns a dictionary containing the paginated items, total number of items, total pages, 
current page, and page size.
The example usage demonstrates how to use the `paginate_and_filter` function with a sample list of items 
and a filter function that filters items containing the letter 'a'. It prints the paginated results for 
the specified page number and page size.
'''

from dbm import sqlite3


def get_paginated_users(page=1, limit=20):
    offset = (page - 1) * limit
    con = sqlite3.connect('example.db')
    cursor = con.execute(
        "SELECT * FROM users ORDER BY id LIMIT ? OFFSET ?",
        (limit, offset)
    )
    data = cursor.fetchall()

    total = con.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "data": [dict(row) for row in data]
    }


def get_filtered_users(filter_value, page=1, limit=20):
    offset = (page - 1) * limit
    con = sqlite3.connect('example.db')
    cursor = con.execute(
        "SELECT * FROM users WHERE name LIKE ? ORDER BY id LIMIT ? OFFSET ?",
        (f"%{filter_value}%", limit, offset)
    )
    data = cursor.fetchall()

    total = con.execute(
        "SELECT COUNT(*) FROM users WHERE name LIKE ?",
        (f"%{filter_value}%",)
    ).fetchone()[0]

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "data": [dict(row) for row in data]
    }