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

def bt_dang9_p2_b2_c2_ds6(self):
    # 4 digits {0, 2, 4, 5} or {0, 1, 3, 5} -> BT 2.16 style
    from itertools import permutations
    digs = random.choice([[0, 2, 4, 5], [0, 1, 3, 5], [0, 2, 5, 8], [0, 1, 4, 7]])
    valid3 = sorted([p[0] * 100 + p[1] * 10 + p[2] for p in permutations(digs, 3) if p[0] != 0 and sum(p) % 3 == 0])
    valid9 = sorted([p[0] * 100 + p[1] * 10 + p[2] for p in permutations(digs, 3) if p[0] != 0 and sum(p) % 9 == 0])
    min3 = valid3[0]
    max3 = valid3[-1]

    noidungcauhoi = "Từ bốn chữ số $%s$; $%s$; $%s$; $%s$, lập các số tự nhiên có ba chữ số khác nhau." % (digs[0], digs[1], digs[2], digs[3])
    list_nb = [
        ("\\True Số lớn nhất có ba chữ số khác nhau chia hết cho $3$ lập được là $%s$" % (max3),
         "Các số có ba chữ số khác nhau chia hết cho $3$ gồm $%s$, số lớn nhất là $%s$." % ("; ".join(str(x) for x in valid3), max3)),
        ("Số nhỏ nhất có ba chữ số khác nhau chia hết cho $3$ là $%s$" % (min3 + 1),
         "Sai vì $%s$ có tổng chữ số không chia hết cho $3$ (hoặc không dùng đúng bộ chữ số); số nhỏ nhất là $%s$." % (min3 + 1, min3))
    ]
    list_th = [
        ("\\True Có tất cả $%s$ số có ba chữ số khác nhau chia hết cho $3$" % (len(valid3)),
         "Liệt kê các bộ ba chữ số có tổng chia hết cho $3$ rồi hoán vị (hàng trăm khác $0$), ta được $%s$ số." % (len(valid3))),
        ("Chỉ lập được $4$ số có ba chữ số khác nhau chia hết cho $3$",
         "Sai vì lập được $%s$ số chia hết cho $3$." % (len(valid3)))
    ]
    if len(valid9) > 0:
        list_vd = [
            ("\\True Số lớn nhất chia hết cho $9$ lập được là $%s$" % (valid9[-1]),
             "Các số chia hết cho $9$ gồm $%s$, số lớn nhất là $%s$." % ("; ".join(str(x) for x in valid9), valid9[-1])),
            ("Không lập được số nào có ba chữ số khác nhau chia hết cho $9$",
             "Sai vì có bộ chữ số tổng bằng $9$ (hoặc $18$), lập được $%s$ số chia hết cho $9$." % (len(valid9)))
        ]
    else:
        list_vd = [
            ("\\True Không lập được số nào có ba chữ số khác nhau chia hết cho $9$",
             "Không có ba chữ số nào trong bốn chữ số đã cho có tổng chia hết cho $9$."),
            ("Số %s chia hết cho $9$" % (max3),
             "Sai vì tổng các chữ số của $%s$ là $%s \\not\\vdots 9$." % (max3, sum(int(c) for c in str(max3))))
        ]
    div3_and_5 = [x for x in valid3 if x % 5 == 0]
    list_vdc = [
        ("\\True Có đúng $%s$ số vừa chia hết cho $3$ vừa chia hết cho $5$" % (len(div3_and_5)),
         "Các số vừa chia hết cho $3$ vừa chia hết cho $5$ là: $%s$ (gồm $%s$ số)." % ("; ".join(str(x) for x in div3_and_5) if div3_and_5 else "\\emptyset", len(div3_and_5))),
        ("Mọi số chia hết cho $3$ lập được đều chia hết cho $2$",
         "Sai vì trong các số lập được có số tận cùng là chữ số lẻ, không chia hết cho $2$." if any(x % 2 == 1 for x in valid3) else "Sai vì mọi số có $3$ chữ số trên đều có tổng không chia hết cho $9$ hoặc thử $%s$." % (min3))
    ]
    if all(x % 2 == 0 for x in valid3):
        list_vdc[1] = (
            "Không có số nào lập được chia hết cho $2$",
            "Sai vì có số $%s$ chia hết cho $2$." % (valid3[0])
        )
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
