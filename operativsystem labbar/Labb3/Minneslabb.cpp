#include <iostream>
#include <cstdint>
#include <new>

using namespace std;

int main (){
	
	cout << "Vilken storlek vill du köra?\n";
	cout << "1. Stor (1 GiB)\n";
	cout << "2. liten (1 KiB)\n";

	int val;
	int64_t chunkSize = 0; 
	cin >> val;

	if(val == 1) {
		chunkSize = 1024 * 1024 * 1024; // 1 GiB
		cout << "Du valde storlek: 1 GiB\n";
	} else if(val == 2) {
		chunkSize = 1024; // 1 KiB
		cout << "Du valde storlek: 1 KiB\n";
	} else {
		cout << "Ogiltigt val\n";
		return 0;
	}
	int64_t total = 0;
	
	while (true) {
		
		try {
			new char[chunkSize];
			total = total + chunkSize;
			if(total % (1024 * 1024) == 0) {
				cout << "Totalt allokerade: " << total / (1024 * 1024) << " MiB" << endl;
			}

		}

		catch(const bad_alloc& e){
			cout << "Misslyckades med att allokera minne: " << e.what() << endl;
			cout << "Misslyckade efter att ha allokerat totalt: " << total << " byte (" << total / (1024 * 1024) << " MiB)" << endl;
			cout << " Avsluta genom Enter";
			cin.ignore(1000, '\n');
			cin.get();
			break;
		
		}
				
	
	}

}