# AirFiber sales, installation and maintenance

Trace a broadband order from plan confirmation through radio checks, activation and customer handover.

## Example

A wireless link is unstable and the gateway has no WAN address. Investigate signal quality first, then repeat the addressing check. A working wired connection helps isolate a local Wi-Fi fault.

## Sample output

~~~text
1 Confirm customer plan and serviceability before installation
2 Schedule installation and check equipment placement
3 Investigate radio link quality and placement
4 Verify activation and provisioning records
5 Check WAN addressing and DHCP
6 Test gateway reachability, DNS and upstream service
7 Check local Wi-Fi coverage and interference
8 Repeat the original customer task before closing
9 Service verified: document results and hand over
~~~

## Run and verify

Use Python 3.9 or newer. No packages or credentials are required. From this directory run the following command.

~~~sh
python3 airfiber_service.py
~~~

The script runs its assertions and prints the sample results. Change the example inputs in [airfiber_service.py](airfiber_service.py) to explore other cases. Update the expected checks when you change the test data.

Independent portfolio exercise by [Mohsin Hassan](https://github.com/Mohsin2496). All cases are synthetic. No employer systems, customer records or live equipment are accessed.
