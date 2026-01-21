import json

class ParserService:
    @staticmethod
    def parse_llm_output(output: str):
        try:
            return json.loads(output)
        except:
            first = output.find('{')
            last = output.rfind('}')
            if first != -1 and last != -1:
                return json.loads(output[first:last+1])
            return {}

