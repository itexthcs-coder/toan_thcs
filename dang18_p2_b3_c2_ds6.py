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

def bt_dang18_p2_b3_c2_ds6(self):
    pool = [
        (30, 1, [2, 3, 5, 6, 10, 15]),
        (40, 3, [4, 5, 8, 10, 20]),
        (36, 3, [4, 6, 9, 12, 18]),
        (42, 2, [3, 6, 7, 14, 21]),
    ]
    n_stu, min_k, valid_sizes = random.choice(pool)
    divs = [d for d in range(1, n_stu + 1) if n_stu % d == 0]
    bad_sz = 7 if n_stu != 42 else 5

    noidungcauhoi = (
        "Một lớp học có $%s$ học sinh. Cô giáo muốn chia đều lớp thành các nhóm có số người bằng nhau để làm dự án học tập, "
        "biết mỗi nhóm có nhiều hơn $%s$ người (và nhỏ hơn $%s$ người)."
        % (n_stu, min_k, n_stu)
    )
    list_nb = [
        ("\\True Số học sinh ở mỗi nhóm phải là ước của $%s$ và lớn hơn $%s$" % (n_stu, min_k),
         "Để chia đều $%s$ học sinh thì số người mỗi nhóm phải thuộc $\\text{Ư}(%s)$, kết hợp lớn hơn $%s$ và nhỏ hơn $%s$." % (n_stu, n_stu, min_k, n_stu)),
        ("Mỗi nhóm có thể có $%s$ học sinh" % (bad_sz),
         "Sai vì $%s \\not\\vdots %s$ nên không chia đều được." % (n_stu, bad_sz))
    ]
    list_th = [
        ("\\True Có thể chia thành các nhóm có $%s$ người hoặc $%s$ người" % (valid_sizes[0], valid_sizes[1]),
         "Vì $%s$ và $%s$ đều là ước của $%s$ và lớn hơn $%s$." % (valid_sizes[0], valid_sizes[1], n_stu, min_k)),
        ("Nếu chia mỗi nhóm $%s$ người thì được $%s$ nhóm" % (valid_sizes[0], n_stu // valid_sizes[0] + 1),
         "Sai vì $%s : %s = %s$ nhóm." % (n_stu, valid_sizes[0], n_stu // valid_sizes[0]))
    ]
    list_vd = [
        ("\\True Các số lượng học sinh mỗi nhóm có thể chọn là: $%s$" % ("; ".join(str(x) for x in valid_sizes)),
         "Ta có $\\text{Ư}(%s) = \\{%s\\}$. Các ước lớn hơn $%s$ và nhỏ hơn $%s$ là $\\{%s\\}$." % (n_stu, "; ".join(str(d) for d in divs), min_k, n_stu, "; ".join(str(x) for x in valid_sizes))),
        ("Số lượng ước tự nhiên của $%s$ bằng $%s$" % (n_stu, len(valid_sizes)),
         "Sai vì $%s$ có tất cả $%s$ ước tự nhiên." % (n_stu, len(divs)))
    ]
    p_divs = [d for d in divs if d >= 2 and all(d % k != 0 for k in range(2, int(d ** 0.5) + 1))]
    list_vdc = [
        ("\\True Số $%s$ có đúng $%s$ ước nguyên tố là $%s$" % (n_stu, len(p_divs), "; ".join(str(x) for x in p_divs)),
         "Phân tích nguyên tố của $%s$ chỉ chứa các thừa số nguyên tố là $%s$." % (n_stu, "; ".join(str(x) for x in p_divs))),
        ("Không thể chia đều $%s$ học sinh thành $2$ nhóm" % (n_stu),
         "Sai vì $%s$ chẵn nên luôn chia đều được thành $2$ nhóm, mỗi nhóm $%s$ học sinh." % (n_stu, n_stu // 2))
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
