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

def bt_dang20_p2_b3_c2_ds6(self):
    # Style Ví dụ 1 p.43: Performing arts team of 36 or 48 members arranged into equal rows of 3..12 members
    pool = [
        (36, 3, 12, [(3, 12), (4, 9), (6, 6), (9, 4), (12, 3)]),
        (48, 3, 12, [(3, 16), (4, 12), (6, 8), (8, 6), (12, 4)]),
        (40, 4, 12, [(4, 10), (5, 8), (8, 5), (10, 4)]),
    ]
    n, lo, hi, ways = random.choice(pool)
    divs = [d for d in range(1, n + 1) if n % d == 0]
    bad_row = [x for x in range(lo, hi + 1) if n % x != 0][0]

    noidungcauhoi = "Một đội văn nghệ có $%s$ bạn, được xếp thành các hàng có số người bằng nhau, biết mỗi hàng có từ $%s$ đến $%s$ bạn." % (n, lo, hi)
    list_nb = [
        ("\\True Số bạn ở mỗi hàng phải là ước của $%s$ và nằm trong đoạn từ $%s$ đến $%s$" % (n, lo, hi),
         "Vì xếp đều $%s$ bạn nên số bạn mỗi hàng là ước của $%s$ thuộc $[%s; %s]$." % (n, n, lo, hi)),
        ("Có thể xếp mỗi hàng đúng $%s$ bạn" % (bad_row),
         "Sai vì $%s \\not\\vdots %s$ nên không xếp đều được." % (n, bad_row))
    ]
    list_th = [
        ("\\True Số bạn ở mỗi hàng có thể chọn từ tập hợp $\\{%s\\}$" % ("; ".join(str(w[0]) for w in ways)),
         "Ta có $\\text{Ư}(%s) = \\{%s\\}$. Các ước từ $%s$ đến $%s$ là $\\{%s\\}$." % (n, "; ".join(str(d) for d in divs), lo, hi, "; ".join(str(w[0]) for w in ways))),
        ("Chỉ có $3$ cách xếp hàng thỏa mãn điều kiện bài toán",
         "Sai vì có tới $%s$ cách xếp hàng tương ứng với $%s$ giá trị của số bạn mỗi hàng." % (len(ways), len(ways)))
    ]
    w_mid = ways[1]
    list_vd = [
        ("\\True Nếu xếp mỗi hàng $%s$ bạn thì đội văn nghệ xếp được thành $%s$ hàng" % (w_mid[0], w_mid[1]),
         "Số hàng là $%s : %s = %s$ (hàng)." % (n, w_mid[0], w_mid[1])),
        ("Cách xếp tạo ra nhiều hàng nhất là xếp mỗi hàng $%s$ bạn" % (hi),
         "Sai vì để có nhiều hàng nhất thì mỗi hàng phải ít bạn nhất, tức $%s$ bạn mỗi hàng (cho $%s$ hàng)." % (ways[0][0], ways[0][1]))
    ]
    list_vdc = [
        ("\\True Tổng số bạn ở cách xếp ít hàng nhất cũng vẫn bằng $%s$ bạn, và khi đó có $%s$ hàng" % (n, ways[-1][1]),
         "Ít hàng nhất khi mỗi hàng có nhiều bạn nhất ($%s$ bạn), khi đó số hàng là $%s : %s = %s$ (hàng)." % (ways[-1][0], n, ways[-1][0], ways[-1][1])),
        ("Số $%s$ có ước nguyên tố là $7$" % (n),
         "Sai vì $%s$ không chia hết cho $7$ (phân tích nguyên tố của $%s$ chỉ gồm $2$ và %s)." % (n, n, "3" if n in (36, 48) else "5"))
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
