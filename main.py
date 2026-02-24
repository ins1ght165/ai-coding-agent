import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
	load_dotenv()
	api_key = os.environ.get("GEMINI_API_KEY")

	if api_key is None:
		raise RuntimeError(
			"GEMINI_API_KEY not found. Please ensure it is set in your .env file."
		)

	parser = argparse.ArgumentParser(description="Chatbot")
	parser.add_argument("user_prompt", type=str, help="User prompt")
	parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
	args = parser.parse_args()

	messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
	client = genai.Client(api_key=api_key)

	for i in range(20):
		response = client.models.generate_content(
	    		model="gemini-2.5-flash",
	    		contents=messages,
	    		config=types.GenerateContentConfig(
	    			tools=[available_functions], system_instruction=system_prompt
			)
		)

		if response.candidates:
    			for candidate in response.candidates:
        			messages.append(candidate.content)

		metadata = response.usage_metadata

		if metadata is None:
			raise RuntimeError(
				"Failed API request. Troubleshoot API logic."
			)
		if args.verbose:
			print(f"User prompt: {args.user_prompt}")
			prompt_token_count = metadata.prompt_token_count
			response_token_count = metadata.candidates_token_count
			print(f"Prompt tokens: {prompt_token_count}\nResponse tokens: {response_token_count}")

		function_calls = response.function_calls
		function_responses = []

		if function_calls is not None:
			for call in function_calls:
				function_call_result = call_function(call, args.verbose)
				if (
	                		not function_call_result.parts
	                		or function_call_result.parts[0].function_response is None
	                		or function_call_result.parts[0].function_response.response is None
	        		):
	                		raise RuntimeError("Expected non-empty .parts list or response however, received None or empty instead.")
				function_responses.append(function_call_result.parts[0])
				if args.verbose:
					print(f"-> {function_call_result.parts[0].function_response.response}")
			messages.append(types.Content(role="user", parts=function_responses))
		else:
			print(response.text)
			break
	else:
		print("Model limit reached. Could not resolve issue.")
		sys.exit(1)

if __name__ == "__main__":
	main()
