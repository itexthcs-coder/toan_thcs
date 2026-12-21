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

def bt_dang19_p2_b3_c2_ds6(self):
    # Style BT 2.24 p.42: 1 officer + N soldiers (N in {33, 34, 35, 39}) -> arrange the N soldiers into equal rows (more than 1 row or 1 row?)
    # BT 2.24: 33 soldiers: divisors of 33 are 1, 3, 11, 33 -> 4 ways (1 row of 33, 3 rows of 11, 11 rows of 3, 33 rows of 1)
    soldiers = random.choice([33, 34, 35, 38, 39])
    total = soldiers + 1
    divs = [d for d in range(1, soldiers + 1) if soldiers % d == 0]
    p1, p2 = divs[1], divs[2]

    noidungcauhoi = (
        "Trong một buổi nghi lễ, đội tiêu binh gồm có $1$ sĩ quan chỉ huy đứng đầu và $%s$ chiến sĩ phía sau. "
        "Người ta sắp xếp $%s$ chiến sĩ đó thành các hàng đều nhau (mỗi hàng có số chiến sĩ như nhau)."
        % (soldiers, soldiers)
    )
    list_nb = [
        ("\\True Số chiến sĩ ($%s$ người) phân tích ra thừa số nguyên tố là $%s = %s \\cdot %s$" % (soldiers, soldiers, p1, p2),
         "Vì $%s$ và $%s$ đều là số nguyên tố nên $%s = %s \\cdot %s$." % (p1, p2, soldiers, p1, p2)),
        ("Số $%s$ là một số nguyên tố" % (soldiers),
         "Sai vì $%s = %s \\cdot %s$ nên $%s$ là hợp số." % (soldiers, p1, p2, soldiers))
    ]
    list_th = [
        ("\\True Tập hợp các ước của $%s$ là $\\text{Ư}(%s) = \\{1; %s; %s; %s\\}$" % (soldiers, soldiers, p1, p2, soldiers),
         "Từ $%s = %s \\cdot %s$, các ước của $%s$ gồm $1; %s; %s; %s$." % (soldiers, p1, p2, soldiers, p1, p2, soldiers)),
        ("Có thể xếp $%s$ chiến sĩ thành $%s$ hàng bằng nhau" % (soldiers, 2 if soldiers % 2 == 1 else 5),
         "Sai vì $%s$ không chia hết cho $%s$." % (soldiers, 2 if soldiers % 2 == 1 else 5))
    ]
    list_vd = [
        ("\\True Nếu tính cả $1$ hàng ($%s$ chiến sĩ) và $%s$ hàng (mỗi hàng $1$ chiến sĩ), có tất cả $4$ cách xếp hàng" % (soldiers, soldiers),
         "Mỗi ước của $%s$ tương ứng với một cách chọn số hàng, mà $\\text{Ư}(%s)$ có $4$ phần tử nên có $4$ cách xếp." % (soldiers, soldiers)),
        ("Nếu mỗi hàng có nhiều hơn $1$ chiến sĩ và có nhiều hơn $1$ hàng thì có $4$ cách xếp",
         "Sai vì khi bỏ trường hợp $1$ hàng và $%s$ hàng, chỉ còn $2$ cách xếp ($%s$ hàng hoặc $%s$ hàng)." % (soldiers, p1, p2))
    ]
    list_vdc = [
        ("\\True Tổng số người của đội tiêu binh (tính cả sĩ quan chỉ huy) là $%s$ người" % (total),
         "Tổng số người gồm $1$ sĩ quan và $%s$ chiến sĩ là $1 + %s = %s$ (người)." % (soldiers, soldiers, total)),
        ("Số $%s$ có nhiều hơn hai ước nguyên tố" % (soldiers),
         "Sai vì $%s = %s \\cdot %s$ chỉ có đúng $2$ ước nguyên tố là $%s$ và $%s$." % (soldiers, p1, p2, p1, p2))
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
