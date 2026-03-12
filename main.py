# Simple Workflow Decision Engine

def evaluate_rules(request):
    
    credit_score = request.get("credit_score", 0)

    if credit_score > 700:
        return {
            "decision": "APPROVED",
            "reason": "credit_score greater than 700"
        }

    elif credit_score < 600:
        return {
            "decision": "REJECTED",
            "reason": "credit_score below minimum threshold"
        }

    else:
        return {
            "decision": "MANUAL_REVIEWS",
            "reason": "credit_score between 600 and 700"
        }


def process_request(request):
    
    result = evaluate_rules(request)

    audit_log = {
        "request": request,
        "decision": result["decision"],
        "reason": result["reason"]
    }

    return audit_log


if __name__ == "__main__":

    sample_request = {
        "request_id": "REQ001",
        "credit_score": 720,
        "income": 50000
    }

    result = process_request(sample_request)

    print("Decision Result:")
    print(result)
