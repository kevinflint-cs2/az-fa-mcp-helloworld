"""Azure Functions app with HTTP and Timer triggers."""

import logging
from datetime import UTC, datetime

import azure.functions as func

app = func.FunctionApp()


@app.function_name(name="HttpTrigger")
@app.route(route="hello", methods=["GET", "POST"])
def http_trigger(req: func.HttpRequest) -> func.HttpResponse:
    """HTTP trigger function that returns a greeting message.

    Args:
        req: The HTTP request object

    Returns:
        HTTP response with greeting message
    """
    logging.info("Python HTTP trigger function processed a request.")

    name = req.params.get("name")
    if not name:
        try:
            req_body = req.get_json()
            if req_body:
                name = req_body.get("name")
        except (ValueError, UnicodeDecodeError):
            pass

    if name:
        return func.HttpResponse(
            f"Hello, {name}! This HTTP triggered function executed successfully.",
            status_code=200,
        )
    else:
        return func.HttpResponse(
            "This HTTP triggered function executed successfully. "
            "Pass a name in the query string or in the request body for a personalized response.",
            status_code=200,
        )


@app.function_name(name="TimerTrigger")
@app.schedule(schedule="0 */5 * * * *", arg_name="timer", run_on_startup=False)
def timer_trigger(timer: func.TimerRequest) -> None:
    """Timer trigger function that runs every 5 minutes.

    Args:
        timer: The timer request object with schedule information
    """
    utc_timestamp = datetime.now(UTC).isoformat()

    if timer.past_due:
        logging.info("The timer is past due!")

    logging.info("Python timer trigger function executed at %s", utc_timestamp)
