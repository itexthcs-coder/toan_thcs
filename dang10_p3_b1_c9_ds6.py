import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang10_p3_b1_c9_ds6(self):
    primes_set = {2, 3, 5, 7, 11, 13, 17, 19}
    pool = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    raw = [random.choice(pool) for _ in range(12)]
    matched = [x for x in raw if x in primes_set]
    ask = random.choice(['count', 'sum'])
    if ask == 'count':
        ans = len(matched)
        ask_txt = 'Có tất cả bao nhiêu số liệu trong dãy là số nguyên tố?'
        end_txt = 'Vậy có $%d$ số liệu là số nguyên tố.' % ans
    else:
        ans = sum(matched)
        ask_txt = 'Tính tổng tất cả các số liệu là số nguyên tố trong dãy trên.'
        end_txt = 'Tổng của chúng là: $%s = %d$. Vậy đáp án là $%d$.' % (' + '.join(str(x) for x in matched) if matched else '0', ans, ans)
    kq_str = str(ans)
    noidungcauhoi = ('Cho dãy $12$ số liệu thô thu được từ thí nghiệm chọn số ngẫu nhiên:\\\\\n%s.\\\\\n%s' % ('; '.join('$%d$' % x for x in raw), ask_txt))
    loigiai = ('Các số nguyên tố xuất hiện trong dãy (tính cả các lần lặp) là: %s.\\\\\n%s' % (', '.join('$%d$' % x for x in matched) if matched else 'không có số nào', end_txt))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
