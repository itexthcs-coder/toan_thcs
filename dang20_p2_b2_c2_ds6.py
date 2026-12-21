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

def bt_dang20_p2_b2_c2_ds6(self):
    # Inspired by Thử thách nhỏ p.36: list of 4 numbers checked for divisibility by 2 or 3!
    n1 = 6 * random.randint(4, 15)           # div by 2 and 3
    n2 = 6 * random.randint(4, 15) + random.choice([2, 4])   # div by 2, not 3
    n3 = 6 * random.randint(4, 15) + 3       # div by 3, not 2
    n4 = 6 * random.randint(4, 15) + random.choice([1, 5])   # neither 2 nor 3

    noidungcauhoi = (
        "Trong trò chơi tìm đường đến siêu thị, người chơi chỉ được bước qua các ô chứa số chia hết cho $2$ hoặc chia hết cho $3$. "
        "Xét bốn ô mang số lần lượt là: $%s$; $%s$; $%s$; $%s$."
        % (n1, n2, n3, n4)
    )
    list_nb = [
        ("\\True Ô mang số $%s$ đi qua được vì $%s$ chia hết cho cả $2$ và $3$" % (n1, n1),
         "Số $%s$ tận cùng là $%s$ ($\\vdots 2$) và tổng các chữ số bằng $%s \\vdots 3$, nên chia hết cho cả $2$ và $3$." % (n1, n1 % 10, sum(int(c) for c in str(n1)))),
        ("Ô mang số $%s$ không đi qua được vì không chia hết cho $3$" % (n2),
         "Sai vì điều kiện là chia hết cho $2$ \\textbf{hoặc} chia hết cho $3$; số $%s$ chia hết cho $2$ nên vẫn đi qua được." % (n2))
    ]
    list_th = [
        ("\\True Ô mang số $%s$ đi qua được vì $%s$ chia hết cho $3$" % (n3, n3),
         "Số $%s$ có tổng chữ số bằng $%s \\vdots 3$ nên đi qua được." % (n3, sum(int(c) for c in str(n3)))),
        ("Ô mang số $%s$ chia hết cho $2$" % (n3),
         "Sai vì $%s$ có chữ số tận cùng là $%s$ (số lẻ) nên không chia hết cho $2$." % (n3, n3 % 10))
    ]
    list_vd = [
        ("\\True Ô mang số $%s$ không đi qua được vì vừa không chia hết cho $2$, vừa không chia hết cho $3$" % (n4),
         "Số $%s$ tận cùng là $%s$ ($\\not\\vdots 2$) và tổng các chữ số là $%s \\not\\vdots 3$, nên không đi qua được." % (n4, n4 % 10, sum(int(c) for c in str(n4)))),
        ("Cả bốn ô trên đều có thể đi qua được theo quy tắc của trò chơi",
         "Sai vì ô mang số $%s$ không chia hết cho cả $2$ và $3$." % (n4))
    ]
    list_vdc = [
        ("\\True Có đúng $3$ ô trong bốn ô đã cho thỏa mãn quy tắc để đi qua",
         "Ba ô đi qua được là $%s; %s; %s$; chỉ có ô $%s$ bị chặn." % (n1, n2, n3, n4)),
        ("Tổng của bốn số trên là một số chia hết cho $3$" if (n1 + n2 + n3 + n4) % 3 != 0 else "Tổng của bốn số trên là một số chia hết cho $2$",
         "Sai vì %s." % ("tổng bằng $%s$ chia $3$ dư $%s$" % (n1 + n2 + n3 + n4, (n1 + n2 + n3 + n4) % 3) if (n1 + n2 + n3 + n4) % 3 != 0 else "tổng bằng $%s$ tận cùng lẻ nên không chia hết cho $2$" % (n1 + n2 + n3 + n4)))
    ]
    # Make sure (n1+n2+n3+n4)%3 != 0 AND %2 != 0? Check: n1=0(mod6), n2=2 or 4(mod6), n3=3(mod6), n4=1 or 5(mod6).
    # Sum mod 2 = 0 + 0 + 1 + 1 = 0 (always even!). Sum mod 3 = 0 + (2 or 1) + 0 + (1 or 2).
    # If n2%3 + n4%3 == 3, sum % 3 == 0!! Fix by asserting directly about (n2 + n4) or check sum % 3!
    if (n1 + n2 + n3 + n4) % 3 != 0:
        list_vdc[1] = ("Tổng của bốn số trên chia hết cho $3$", "Sai vì tổng bốn số là $%s$, có tổng chữ số bằng $%s \\not\\vdots 3$." % (n1 + n2 + n3 + n4, sum(int(c) for c in str(n1 + n2 + n3 + n4))))
    else:
        list_vdc[1] = ("Tổng $%s + %s$ chia hết cho $2$" % (n1, n3), "Sai vì $%s \\vdots 2$ còn $%s \\not\\vdots 2$ nên $(%s + %s) \\not\\vdots 2$." % (n1, n3, n1, n3))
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
