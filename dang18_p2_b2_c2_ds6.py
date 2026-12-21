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

def bt_dang18_p2_b2_c2_ds6(self):
    teams = random.randint(14, 24)
    stu = teams * 9
    sum_d = sum(int(c) for c in str(stu))
    even_txt = "chia hết cho $2$" if stu % 2 == 0 else "không chia hết cho $2$"

    noidungcauhoi = "Có $%s$ học sinh tham gia chương trình đào tạo bóng đá, được chia thành các đội sao cho mỗi đội cần có $9$ học sinh." % (stu)
    list_nb = [
        ("\\True Số $%s$ có tổng các chữ số bằng $%s$ nên chia hết cho $9$" % (stu, sum_d),
         "Tổng các chữ số của $%s$ là $%s = %s \\vdots 9$, suy ra $%s \\vdots 9$." % (stu, " + ".join(list(str(stu))), sum_d, stu)),
        ("Số $%s$ không chia hết cho $3$" % (stu),
         "Sai vì $%s \\vdots 9$ nên $%s$ cũng chia hết cho $3$." % (stu, stu))
    ]
    list_th = [
        ("\\True Tất cả các đội bóng đá đều có đủ $9$ học sinh (không có đội nào thiếu)",
         "Vì $%s \\vdots 9$ ($%s : 9 = %s$) nên chia vừa khít thành $%s$ đội, mỗi đội đủ $9$ học sinh." % (stu, stu, teams, teams)),
        ("Có một đội không đủ $9$ học sinh",
         "Sai vì $%s$ chia hết cho $9$ nên không dư học sinh nào." % (stu))
    ]
    list_vd = [
        ("\\True Số đội bóng đá chia được là $%s$ đội" % (teams),
         "Số đội bóng đá chia được là $%s : 9 = %s$ (đội)." % (stu, teams)),
        ("Nếu chuyển sang chia thành các đội mỗi đội $5$ học sinh thì vẫn vừa đủ không dư ai" if stu % 5 != 0 else "Nếu mỗi đội $5$ học sinh thì không đủ",
         "Sai vì %s." % ("$%s$ tận cùng là $%s \\not\\vdots 5$" % (stu, stu % 10) if stu % 5 != 0 else "$%s$ tận cùng là $%s \\vdots 5$" % (stu, stu % 10)))
    ]
    if stu % 5 == 0:
        list_vd[1] = (
            "Nếu có thêm $1$ học sinh đăng kí nữa thì vẫn chia đều được thành các đội $9$ người",
            "Sai vì $%s + 1 = %s$ không chia hết cho $9$." % (stu, stu + 1)
        )
    list_vdc = [
        ("\\True Nếu bổ sung thêm $9$ học sinh nữa thì chia được thành $%s$ đội đủ $9$ người" % (teams + 1),
         "Thêm $9$ học sinh nữa tức thêm đúng $1$ đội, nên có $%s + 1 = %s$ đội." % (teams, teams + 1)),
        ("Nếu giảm mỗi đội xuống còn $2$ học sinh thì với $%s$ học sinh ban đầu có thể chia vừa hết" if stu % 2 == 1 else "Nếu có thêm $3$ học sinh nữa thì số học sinh mới chia hết cho $9$",
         "Sai vì %s." % ("$%s$ là số lẻ nên không chia hết cho $2$" % (stu) if stu % 2 == 1 else "$%s + 3 = %s$ chia $9$ dư $3$" % (stu, stu + 3)))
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
