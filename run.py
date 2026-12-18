#!/usr/bin/env python3

import collector
import summarizer
import mailer

def main():
    collector.main()
    summarizer.main()
    mailer.main()

if __name__ == "__main__":
    main()
