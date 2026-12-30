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
def bt_dang2_p4_b5_c9_ds6(self):
    primes = [2, 3, 5]
    comps = [4, 6]
    while True:
        d = random.choice([2, 3])
        p_not = random.choice([2, 3])
        r = random.randint(1, 6)
        k_div = random.choice([6, 12])
        if d != p_not:
            break
    fav_A = [x for x in range(1, 7) if (x in comps or x % d == 0)]
    fav_B = [x for x in range(1, 7) if x % p_not != 0]
    fav_AB = [x for x in fav_A if x in fav_B]
    ev_p = (r in primes)
    ev_u = (k_div % r == 0)
    ev_m = (r % 2 == 1 and r >= 3)
    noidungcauhoi = (
        'Gieo một con xúc xắc cân đối $6$ mặt và quan sát số chấm xuất hiện ở mặt trên cùng.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tập hợp các kết quả có thể để sự kiện $A$: “Số chấm là hợp số hoặc chia hết cho $%d$” xảy ra và sự kiện $B$: “Số chấm không chia hết cho $%d$” xảy ra. Tìm các kết quả làm cho cả hai sự kiện $A$ và $B$ cùng xảy ra.\n'
        '\\item Giả sử trong một lần gieo thu được mặt $%d$ chấm. Trong các sự kiện sau, sự kiện nào xảy ra, sự kiện nào không xảy ra? Giải thích:\\\\\n'
        '(1) “Số chấm là số nguyên tố”;\\\\\n'
        '(2) “Số chấm là ước của $%d$”;\\\\\n'
        '(3) “Số chấm là số lẻ không nhỏ hơn $3$”.\n'
        '\\end{enumEX}'
    ) % (d, p_not, r, k_div)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các kết quả có thể khi gieo xúc xắc là $1; 2; 3; 4; 5; 6$.\\\\\n'
        '- Trong đó các hợp số là $4; 6$, các số chia hết cho $%d$ là $%s$, nên tập kết quả để $A$ xảy ra là $\\{%s\\}$.\\\\\n'
        '- Tập kết quả để $B$ xảy ra (không chia hết cho $%d$) là $\\{%s\\}$.\\\\\n'
        '- Các kết quả để cả $A$ và $B$ cùng xảy ra là $\\{%s\\}$.\n'
        '\\item Khi số chấm xuất hiện là $%d$:\\\\\n'
        '- Sự kiện (1) %s vì $%d$ %s số nguyên tố.\\\\\n'
        '- Sự kiện (2) %s vì $%d$ %s ước của $%d$.\\\\\n'
        '- Sự kiện (3) %s vì $%d$ %s.\n'
        '\\end{enumEX}'
    ) % (
        d, '; '.join(str(x) for x in range(1, 7) if x % d == 0), '; '.join(str(x) for x in fav_A),
        p_not, '; '.join(str(x) for x in fav_B),
        '; '.join(str(x) for x in fav_AB) if fav_AB else '\\varnothing',
        r,
        'xảy ra' if ev_p else 'không xảy ra', r, 'là' if ev_p else 'không phải là',
        'xảy ra' if ev_u else 'không xảy ra', r, 'là' if ev_u else 'không phải là', k_div,
        'xảy ra' if ev_m else 'không xảy ra', r, 'vừa là số lẻ vừa không nhỏ hơn $3$' if ev_m else 'không thỏa mãn đồng thời là số lẻ và $\\ge 3$'
    )
    return _p4_wrap(noidungcauhoi, loigiai)
