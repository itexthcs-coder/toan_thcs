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
def bt_dang5_p3_b6_c9_ds6(self):
    while True:
        b1 = random.choice([4, 5, 8, 10])
        a1 = random.randint(1, b1 - 1)
        if math.gcd(a1, b1) != 1:
            continue
        n1 = b1 * random.randint(4, 10)
        k1 = (n1 * a1) // b1
        n2 = random.choice([40, 50, 80, 100])
        pct2 = random.choice([20, 25, 30, 35, 40, 45, 55, 60, 65, 70, 75, 80])
        if (n2 * pct2) % 100 == 0:
            k2 = (n2 * pct2) // 100
            ans = k1 - k2
            if ans != 0 and -99 <= ans <= 999 and len(str(ans)) <= 4:
                break
    noidungcauhoi = (
        'Ở dãy thí nghiệm $I$, thực hiện phép thử $%d$ lần thì xác suất thực nghiệm của sự kiện $E$ là $\\dfrac{%d}{%d}$. '
        'Ở dãy thí nghiệm $II$, thực hiện phép thử $%d$ lần thì xác suất thực nghiệm của sự kiện $E$ là $%d\\%%$. '
        'Tính hiệu số lần sự kiện $E$ xảy ra ở dãy $I$ trừ đi số lần xảy ra ở dãy $II$.'
    ) % (n1, a1, b1, n2, pct2)
    loigiai = (
        'Số lần $E$ xảy ra ở dãy $I$ là: $%d \\cdot \\dfrac{%d}{%d} = %d$ (lần).\\\\\n'
        'Số lần $E$ xảy ra ở dãy $II$ là: $%d \\cdot %d\\%% = %d$ (lần).\\\\\n'
        'Hiệu cần tìm là: $%d - %d = %d$.'
    ) % (n1, a1, b1, k1, n2, pct2, k2, k1, k2, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
