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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang10_p4_b1_c9_ds6(self):
    pool = list(range(2, 22))
    raw = [random.choice(pool) for _ in range(12)]
    primes_set = {2, 3, 5, 7, 11, 13, 17, 19}
    evens = [v for v in raw if v % 2 == 0]
    div3 = [v for v in raw if v % 3 == 0]
    primes = [v for v in raw if v in primes_set]
    noidungcauhoi = (
        'Cho dãy gồm $12$ số tự nhiên thu thập từ một nguồn dữ liệu số học:\\\\\n%s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê số lượng các số thỏa mãn từng tính chất: ``Số chẵn\'\', ``Số chia hết cho $3$\'\' và ``Số nguyên tố\'\' (một số có thể được đếm ở nhiều tính chất nếu thỏa mãn).\n'
        '\\item Trong ba tính chất trên, tính chất nào có nhiều số thỏa mãn nhất và tính hiệu số lượng giữa tính chất nhiều nhất với ít nhất.\n'
        '\\end{enumEX}'
    ) % ('; '.join('$%d$' % v for v in raw))
    cnts = [len(evens), len(div3), len(primes)]
    names = ['Số chẵn', 'Số chia hết cho $3$', 'Số nguyên tố']
    mx = max(cnts)
    mn = min(cnts)
    mx_nms = ', '.join(names[i] for i in range(3) if cnts[i] == mx)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê các số theo từng tính chất:\\\\\n'
        '- Số chẵn (%d số): %s;\\\\\n'
        '- Số chia hết cho $3$ (%d số): %s;\\\\\n'
        '- Số nguyên tố (%d số): %s.\\\\\n'
        'Bảng thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Tính chất & Số chẵn & Chia hết cho $3$ & Số nguyên tố \\\\\n'
        '\\hline\n'
        'Số lượng & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Tính chất có nhiều số thỏa mãn nhất là: %s ($%d$ số). Hiệu số giữa tính chất nhiều nhất và ít nhất là: $%d - %d = %d$.\n'
        '\\end{enumEX}'
    ) % (cnts[0], ', '.join('$%d$' % v for v in evens) if evens else 'không có', cnts[1], ', '.join('$%d$' % v for v in div3) if div3 else 'không có', cnts[2], ', '.join('$%d$' % v for v in primes) if primes else 'không có', cnts[0], cnts[1], cnts[2], mx_nms, mx, mx, mn, mx - mn)
    return _p4_wrap(noidungcauhoi, loigiai)
