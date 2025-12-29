def extract(data):
    tuples = []

    for record in data.get("records", []):
        flow_records = record.get("flowRecords", {})
        flows = flow_records.get("flows", [])

        for flow in flows:
            for group in flow.get("flowGroups", []):
                rule_name = group.get("rule", "UNKNOWN_RULE")

                for flow_tuple in group.get("flowTuples", []):
                    tuples.append((rule_name, flow_tuple))

    return tuples
