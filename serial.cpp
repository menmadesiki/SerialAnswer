#include <fcntl.h>
#include <unistd.h>

int main(void){
	int port = open("/dev/pts/1", 0_RDWR);
	int  sign[] = {0xA5, 0x5A, 0x03};
	int  text[] = sign[];
	text[3] = '0x02';
	text[4] = '0x31';
	text[5] = '0x00';
	text[6] = '0xD8';
	text[7] = '0x47';
	write(port, text, sizeof(char) - 1);
	return 0;
}
