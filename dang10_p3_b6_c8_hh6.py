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


def bt_dang10_p3_b6_c8_hh6(self):
    m = random.choice([3, 4, 5, 6, 9, 10])
    ask = random.choice(['nhọn', 'tù'])
    if ask == 'nhọn':
        # 0 < x < 90, chia het cho m
        vals = [k for k in range(m, 90, m)]
        cnt = len(vals)
        noidungcauhoi = ('Có tất cả bao nhiêu số đo (tính bằng độ) là số tự nhiên chia hết cho $%d$ để góc có số đo đó là góc nhọn?' % m)
        loigiai = ('Một góc nhọn có số đo $x^\\circ$ thỏa mãn $0 < x < 90$. Các số tự nhiên chia hết cho $%d$ trong khoảng từ $1$ đến $89$ là: $%d, %d, \\ldots, %d$.\\\\\nSố các số như vậy là: $\\dfrac{%d - %d}{%d} + 1 = %d$.\\\\\nVậy có $%d$ số đo thỏa mãn.' % (m, vals[0], vals[1], vals[-1], vals[-1], vals[0], m, cnt, cnt))
    else:
        # 90 < x < 180, chia het cho m
        vals = [k for k in range(91, 180) if k % m == 0]
        cnt = len(vals)
        noidungcauhoi = ('Có tất cả bao nhiêu số đo (tính bằng độ) là số tự nhiên chia hết cho $%d$ để góc có số đo đó là góc tù?' % m)
        loigiai = ('Một góc tù có số đo $x^\\circ$ thỏa mãn $90 < x < 180$. Các số tự nhiên chia hết cho $%d$ trong khoảng từ $91$ đến $179$ là: $%d, %d, \\ldots, %d$.\\\\\nSố các số như vậy là: $\\dfrac{%d - %d}{%d} + 1 = %d$.\\\\\nVậy có $%d$ số đo thỏa mãn.' % (m, vals[0], vals[1], vals[-1], vals[-1], vals[0], m, cnt, cnt))
    kq_str = str(cnt)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
