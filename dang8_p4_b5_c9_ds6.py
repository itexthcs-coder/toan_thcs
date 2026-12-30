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
def bt_dang8_p4_b5_c9_ds6(self):
    primes_check = lambda n: n > 1 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))
    while True:
        X = sorted(random.sample(range(1, 10), 3))
        Y = sorted(random.sample(range(0, 10), 4))
        all_nums = [10 * a + b for a in X for b in Y]
        div3 = [n for n in all_nums if n % 3 == 0]
        primes = [n for n in all_nums if primes_check(n)]
        no_2_5 = [n for n in all_nums if n % 2 != 0 and n % 5 != 0]
        if len(div3) >= 3 and len(primes) >= 2 and len(no_2_5) >= 2 and len(div3) != len(primes):
            break
    comp_txt = 'nhiều hơn' if len(div3) > len(primes) else 'ít hơn'
    noidungcauhoi = (
        'Cho hai tập hợp chữ số $X = \\{%s\\}$ và $Y = \\{%s\\}$. Chọn ngẫu nhiên một chữ số $a \\in X$ và một chữ số $b \\in Y$ để ghép thành số tự nhiên có hai chữ số $\\overline{ab}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tất cả $12$ số $\\overline{ab}$ có thể tạo thành.\n'
        '\\item Liệt kê các kết quả thuận lợi cho sự kiện $E_1$: “$\\overline{ab}$ chia hết cho $3$” và sự kiện $E_2$: “$\\overline{ab}$ là số nguyên tố”.\n'
        '\\item Trong hai sự kiện $E_1$ và $E_2$, sự kiện nào có nhiều kết quả thuận lợi hơn? Tìm số lớn nhất trong $12$ số tạo được không chia hết cho $2$ và không chia hết cho $5$.\n'
        '\\end{enumEX}'
    ) % ('; '.join(str(x) for x in X), '; '.join(str(x) for x in Y))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tất cả $12$ số $\\overline{ab}$ có thể tạo thành là:\\\\\n$%s$.\n'
        '\\item Xét từng điều kiện trên $12$ số vừa lập:\\\\\n'
        '- Tập kết quả thuận lợi cho $E_1$ (chia hết cho $3$): $%s$ (có $%d$ số).\\\\\n'
        '- Tập kết quả thuận lợi cho $E_2$ (số nguyên tố): $%s$ (có $%d$ số).\n'
        '\\item Sự kiện $E_1$ có %s kết quả thuận lợi so với $E_2$ ($%d$ so với $%d$).\\\\\n'
        'Các số không chia hết cho $2$ và $5$ (tận cùng khác $0; 2; 4; 5; 6; 8$) gồm $%s$, số lớn nhất là $%d$.\n'
        '\\end{enumEX}'
    ) % (
        '; '.join(str(x) for x in all_nums),
        '; '.join(str(x) for x in div3), len(div3),
        '; '.join(str(x) for x in primes), len(primes),
        comp_txt, len(div3), len(primes),
        '; '.join(str(x) for x in no_2_5), max(no_2_5)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
