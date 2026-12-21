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

def bt_dang16_p2_b1_c2_ds6(self):
    groups = random.choice([4, 5, 6])
    boxes = groups
    r = random.randint(1, groups - 1)
    loose = groups * random.randint(8, 15) + r
    total_add = groups - r

    noidungcauhoi = (
        "Trong đợt tổng kết học kì I, một lớp học được thưởng $%s$ cái bút lẻ và được thưởng thêm $%s$ hộp bút nữa "
        "(số bút trong mỗi hộp là như nhau nhưng chưa biết cụ thể). Các bạn dự định chia đều toàn bộ số bút đó cho $%s$ tổ."
        % (loose, boxes, groups)
    )
    list_nb = [
        ("\\True Số bút trong $%s$ hộp luôn là một số chia hết cho $%s$" % (boxes, groups),
         "Gọi số bút trong mỗi hộp là $x$, tổng số bút trong $%s$ hộp là $%s \\cdot x$, luôn chia hết cho $%s$." % (boxes, boxes, groups)),
        ("Vì chưa biết số bút trong mỗi hộp nên không thể kết luận số bút trong $%s$ hộp có chia hết cho $%s$ hay không" % (boxes, groups),
         "Sai vì $%s \\cdot x$ luôn chia hết cho $%s$ bất kể $x$ bằng bao nhiêu." % (boxes, groups))
    ]
    list_th = [
        ("\\True Số bút lẻ ($%s$ cái) không chia hết cho $%s$" % (loose, groups),
         "Ta có $%s : %s = %s$ (dư $%s \\neq 0$) nên $%s \\not\\vdots %s$." % (loose, groups, loose // groups, r, loose, groups)),
        ("Số bút lẻ ($%s$ cái) chia hết cho $%s$" % (loose, groups),
         "Sai vì $%s = %s \\cdot %s + %s$ (còn dư $%s$)." % (loose, loose // groups, groups, r, r))
    ]
    list_vd = [
        ("\\True Lớp không thể chia đều tổng số bút được thưởng cho $%s$ tổ" % (groups),
         "Vì tổng số bút trong $%s$ hộp chia hết cho $%s$, còn $%s \\not\\vdots %s$ nên theo Tính chất $2$, tổng số bút không chia hết cho $%s$." % (boxes, groups, loose, groups, groups)),
        ("Lớp luôn chia đều được toàn bộ số bút cho $%s$ tổ nếu mỗi hộp có số bút chẵn" % (groups),
         "Sai vì tổng số bút có dạng $%s \\cdot x + %s$, luôn không chia hết cho $%s$ với mọi $x$." % (boxes, loose, groups))
    ]
    list_vdc = [
        ("\\True Nếu thưởng thêm cho lớp $%s$ cái bút lẻ nữa thì tổng số bút sẽ chia đều được cho $%s$ tổ" % (total_add, groups),
         "Khi đó số bút lẻ là $%s + %s = %s \\vdots %s$, nên cả hai phần đều chia hết cho $%s$." % (loose, total_add, loose + total_add, groups, groups)),
        ("Nếu bớt đi $%s$ cái bút lẻ thì tổng số bút vẫn không chia đều được cho $%s$ tổ" % (r, groups),
         "Sai vì khi bớt đi $%s$ cái, phần bút lẻ còn $%s \\vdots %s$, nên tổng số bút chia hết cho $%s$." % (r, loose - r, groups, groups))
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
