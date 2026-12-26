# Chapter 06 - Distributed Python

This ZIP contains the Python files visible in your screenshot, arranged into
`Pyro4` and `socket` folders. `__pycache__` and `desktop.ini` are not included.

## Install dependencies
```bash
python -m pip install -r requirements.txt
```
For the Celery example, RabbitMQ must also be installed and running locally.

## Pyro4 - First Example
Open a terminal in `Pyro4/First Example`:
1. `python -m Pyro4.naming`
2. In a second terminal: `python pyro_server.py`
3. In a third terminal: `python pyro_client.py`

## Pyro4 - Second Example (chain)
Open a terminal in `Pyro4/Second Example`:
1. Start the name server: `python -m Pyro4.naming`
2. Start `server_chain_1.py`, `server_chain_2.py`, and `server_chain_3.py`
   in three separate terminals.
3. Run `python client_chain.py` in another terminal.

## Socket example
Open a terminal in the `socket` folder:
1. Run `python client.py` to start the TCP server.
2. In another terminal, run `python client2.py` to connect and receive `mytext.txt`.

## Celery task example
With RabbitMQ running, open a terminal in `socket`:
1. Start worker: `celery -A addTask worker --loglevel=info --pool=solo`
2. In another terminal: `python addTask_main.py`

Note: The Pyro4 and socket files are implementations based on the visible filenames
and the Chapter 6 examples. The socket server/client pairing is arranged so it can
be tested locally. They are not a byte-for-byte download of the repository files.
