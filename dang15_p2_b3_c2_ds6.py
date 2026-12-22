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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang15_p2_b3_c2_ds6(self):
    from itertools import permutations, combinations
    valid_pairs = [(1, 3), (1, 4), (1, 8), (2, 4), (2, 7), (3, 4), (3, 6), (4, 6), (4, 7), (4, 8), (4, 9), (6, 7)]
    d1, d2 = random.choice(valid_pairs)
    digs = sorted([0, 5, d1, d2])
    shown_digs = list(digs)
    random.shuffle(shown_digs)

    div5 = sorted([p[0] * 100 + p[1] * 10 + p[2] for p in permutations(digs, 3) if p[0] != 0 and p[2] in (0, 5)])
    div3 = sorted([p[0] * 100 + p[1] * 10 + p[2] for p in permutations(digs, 3) if p[0] != 0 and sum(p) % 3 == 0])
    div9 = sorted([p[0] * 100 + p[1] * 10 + p[2] for p in permutations(digs, 3) if p[0] != 0 and sum(p) % 9 == 0])

    min_nz = min(d for d in digs if d != 0)
    other_nz = [d for d in digs if d != 0 and d != min_nz]
    min_div5 = div5[0]
    lead_zero_str = "0%s%s" % (min_nz, 5 if min_nz != 5 else other_nz[0])
    odd_div5_ex = [n for n in div5 if n % 2 != 0][0]

    triples3 = [sorted(c) for c in combinations(digs, 3) if sum(c) % 3 == 0]
    triple9 = [sorted(c) for c in combinations(digs, 3) if sum(c) % 9 == 0][0]
    counts_str = " + ".join("4" if 0 in t else "6" for t in triples3)
    triples_desc = " và ".join("$(%s; %s; %s)$" % (t[0], t[1], t[2]) for t in triples3)

    noidungcauhoi = "Từ bốn chữ số $%s$; $%s$; $%s$; $%s$, xét các số tự nhiên có ba chữ số khác nhau được tạo thành." % tuple(shown_digs)
    list_nb = [
        ("\\True Số có ba chữ số khác nhau nhỏ nhất chia hết cho $5$ lập được là $%s$" % min_div5,
         "Để số chia hết cho $5$ thì chữ số tận cùng là $0$ hoặc $5$; chọn hàng trăm nhỏ nhất là $%s$ ta được $%s$." % (min_nz, min_div5)),
        ("Số $%s$ là một số có ba chữ số chia hết cho $5$ lập từ các chữ số trên" % lead_zero_str,
         "Sai vì chữ số hàng trăm không thể bằng $0$.")
    ]
    list_th = [
        ("\\True Có tất cả $%s$ số có ba chữ số khác nhau chia hết cho $5$ lập được" % (len(div5)),
         "Các số có ba chữ số khác nhau chia hết cho $5$ gồm $%s$ ($%s$ số)." % ("; ".join(str(x) for x in div5), len(div5))),
        ("Mọi số có ba chữ số khác nhau chia hết cho $5$ lập được đều chia hết cho $2$",
         "Sai vì các số tận cùng là $5$ (như $%s$) không chia hết cho $2$." % odd_div5_ex)
    ]
    list_vd = [
        ("\\True Các số có ba chữ số khác nhau chia hết cho $3$ lập được gồm có $%s$ số" % (len(div3)),
         "Các bộ ba chữ số có tổng chia hết cho $3$ là %s, lập được $%s = %s$ số là: $%s$." % (triples_desc, counts_str, len(div3), "; ".join(str(x) for x in div3))),
        ("Không có số nào lập từ bốn chữ số trên chia hết cho $9$",
         "Sai vì bộ chữ số $(%s; %s; %s)$ có tổng bằng $%s + %s + %s = %s \\vdots 9$, tạo ra các số chia hết cho $9$ (ví dụ $%s$)." % (triple9[0], triple9[1], triple9[2], triple9[0], triple9[1], triple9[2], sum(triple9), div9[0]))
    ]
    list_vdc = [
        ("\\True Tất cả các số có ba chữ số chia hết cho $5$ hoặc chia hết cho $3$ lập được đều là hợp số",
         "Mỗi số chia hết cho $5$ đều lớn hơn $5$ và chia hết cho $5$; mỗi số chia hết cho $3$ đều lớn hơn $3$ và chia hết cho $3$, nên tất cả đều là hợp số."),
        ("Trong các số chia hết cho $3$ lập được, có một số là số nguyên tố",
         "Sai vì mọi số có ba chữ số chia hết cho $3$ đều lớn hơn $3$ và chia hết cho $3$, nên đều là hợp số.")
    ]
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
