import subprocess
commands = {
	"Network Interfaces":["ip","addr"],
	"Routing Table":["ip","route"],
	"Listening Ports":["ss" , "-tuln"],
	"DNS resolution":["getent","hosts","google.com"],
}
with open("network_report.txt","w")as report:
	for title, command in commands.items():
		result = subprocess.run(
			command,
			capture_output=True,
			text=True
		)
		report.write(f"\n====={title}=====\n")
		report.write(result.stdout or result.stderr)
	print("Network report generated successfully!")


