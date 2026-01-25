from handlers.about import about_handler
from handlers.parents import parents_handler
from handlers.kids import kids_handler
from handlers.partners import partners_handler
from handlers.orgs import orgs_handler


async def router(update, context):
    query = update.callback_query
    data = query.data

    if data == "about" or data.startswith("about_"):
        await about_handler(update, context)

    elif data == "parents":
        await parents_handler(update, context)

    elif data == "kids":
        await kids_handler(update, context)

    elif data == "partners":
        await partners_handler(update, context)

    elif data == "orgs":
        await orgs_handler(update, context)
