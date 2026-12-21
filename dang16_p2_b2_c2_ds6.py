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

def bt_dang16_p2_b2_c2_ds6(self):
    k = random.randint(10, 18)
    len_good = 9 * k
    trees_good = k + 1
    len_bad = len_good + random.choice([3, 4, 5])

    noidungcauhoi = (
        "Trên một bờ đất thẳng dài $%s$ m, bác nông dân dự định trồng một hàng cây dừa sao cho hai cây liên tiếp cách đều nhau $9$ m "
        "và ở hai đầu bờ đất đều trồng cây."
        % (len_good)
    )
    list_nb = [
        ("\\True Độ dài $%s$ m chia hết cho $9$ vì tổng các chữ số của $%s$ chia hết cho $9$" % (len_good, len_good),
         "Số $%s$ có tổng các chữ số là $%s = %s \\vdots 9$ nên $%s \\vdots 9$." % (len_good, " + ".join(list(str(len_good))), sum(int(c) for c in str(len_good)), len_good)),
        ("Khoảng cách giữa các cây là $9$ m nên không cần kiểm tra $%s$ có chia hết cho $9$ hay không" % (len_good),
         "Sai vì muốn khoảng cách đều $9$ m và có cây ở cả hai đầu bờ đất thì chiều dài bờ đất phải chia hết cho $9$." )
    ]
    list_th = [
        ("\\True Bác nông dân hoàn toàn thực hiện được kế hoạch trồng cây như dự định trên",
         "Vì $%s \\vdots 9$ ($%s : 9 = %s$) nên bờ đất chia vừa khít thành $%s$ khoảng đều nhau mỗi khoảng $9$ m." % (len_good, len_good, k, k)),
        ("Số khoảng cách $9$ m trên bờ đất dài $%s$ m là $%s$ khoảng" % (len_good, trees_good),
         "Sai vì số khoảng cách bằng $%s : 9 = %s$ (khoảng)." % (len_good, k))
    ]
    list_vd = [
        ("\\True Tổng số cây dừa bác nông dân cần để trồng là $%s$ cây" % (trees_good),
         "Do trồng cây ở cả hai đầu bờ đất nên số cây nhiều hơn số khoảng $1$ đơn vị: $%s : 9 + 1 = %s + 1 = %s$ (cây)." % (len_good, k, trees_good)),
        ("Tổng số cây dừa cần trồng là $%s$ cây" % (k),
         "Sai vì $%s$ mới là số khoảng; tính cả cây ở hai đầu bờ đất phải là $%s + 1 = %s$ (cây)." % (k, k, trees_good))
    ]
    list_vdc = [
        ("\\True Nếu bờ đất dài $%s$ m thì bác không thể trồng đều $9$ m mà có cây ở cả hai đầu" % (len_bad),
         "Vì $%s$ có tổng các chữ số là $%s \\not\\vdots 9$ nên không chia hết cho $9$, không thể chia thành các khoảng đều $9$ m." % (len_bad, sum(int(c) for c in str(len_bad)))),
        ("Nếu giữ nguyên bờ đất $%s$ m nhưng trồng cách đều $5$ m (cả hai đầu đều có cây) thì luôn thực hiện được" if len_good % 5 != 0 else "Nếu giữ nguyên bờ đất $%s$ m nhưng trồng cách đều $10$ m thì thực hiện được" % (len_good),
         "Sai vì %s không chia hết cho %s." % (len_good, 5 if len_good % 5 != 0 else 10))
    ]
    step_bad = 5 if len_good % 5 != 0 else 10
    list_vdc[1] = (
        "Nếu giữ nguyên bờ đất $%s$ m nhưng trồng cách đều $%s$ m và có cây ở hai đầu thì thực hiện được" % (len_good, step_bad),
        "Sai vì $%s \\not\\vdots %s$ (tận cùng của $%s$ là $%s$)." % (len_good, step_bad, len_good, len_good % 10)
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
