def prepare_input(symptom, show_output, notes):

    return f"""
Network Symptom:

{symptom}

Show Command Outputs:

{show_output}

Packet Tracer Notes:

{notes}
"""