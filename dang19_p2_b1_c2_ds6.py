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

def bt_dang19_p2_b1_c2_ds6(self):
    pool = [
        (45, [3, 5, 9]),
        (42, [2, 3, 6, 7]),
        (36, [2, 3, 4, 6, 9]),
        (40, [2, 4, 5, 8, 10]),
        (54, [2, 3, 6, 9]),
    ]
    n_ath, valid_sizes = random.choice(pool)
    bad_size = [s for s in range(2, 11) if s not in valid_sizes][0]
    s1 = valid_sizes[0]
    s2 = valid_sizes[-1]

    noidungcauhoi = (
        "Đội thể thao của một trường có $%s$ vận động viên. Huấn luyện viên muốn chia đều toàn bộ vận động viên thành các nhóm tập luyện "
        "sao cho mỗi nhóm có ít nhất $2$ người và không quá $10$ người."
        % (n_ath)
    )
    list_nb = [
        ("\\True Số vận động viên trong mỗi nhóm phải là ước của $%s$ và nằm từ $2$ đến $10$" % (n_ath),
         "Để chia đều $%s$ người, số người mỗi nhóm phải là ước của $%s$ thuộc $\\{2; 3; \\dots; 10\\}$." % (n_ath, n_ath)),
        ("Số vận động viên trong mỗi nhóm có thể bằng $%s$" % (bad_size),
         "Sai vì $%s \\not\\vdots %s$ nên không chia đều được thành các nhóm $%s$ người." % (n_ath, bad_size, bad_size))
    ]
    list_th = [
        ("\\True Huấn luyện viên có thể chia thành $%s$ nhóm, mỗi nhóm gồm $%s$ người" % (n_ath // s2, s2),
         "Vì $%s : %s = %s$ và $2 \\le %s \\le 10$ nên chia thành $%s$ nhóm, mỗi nhóm $%s$ người là hợp lệ." % (n_ath, s2, n_ath // s2, s2, n_ath // s2, s2)),
        ("Huấn luyện viên có thể chia đội thành $1$ nhóm gồm cả $%s$ người theo quy định trên" % (n_ath),
         "Sai vì quy định mỗi nhóm không quá $10$ người, mà $%s > 10$." % (n_ath))
    ]
    list_vd = [
        ("\\True Có tất cả $%s$ cách chia nhóm thỏa mãn điều kiện của huấn luyện viên" % (len(valid_sizes)),
         "Các ước của $%s$ từ $2$ đến $10$ là $\\{%s\\}$, tương ứng với $%s$ cách chia." % (n_ath, "; ".join(str(v) for v in valid_sizes), len(valid_sizes))),
        ("Chỉ có $2$ cách chia nhóm thỏa mãn yêu cầu đề bài",
         "Sai vì có $%s$ ước của $%s$ thỏa mãn điều kiện từ $2$ đến $10$, nên có $%s$ cách chia." % (len(valid_sizes), n_ath, len(valid_sizes)))
    ]
    list_vdc = [
        ("\\True Nếu chọn cách chia mà mỗi nhóm có ít người nhất có thể thì được $%s$ nhóm" % (n_ath // s1),
         "Số người ít nhất mỗi nhóm thỏa mãn đề bài là $%s$ người, khi đó số nhóm là $%s : %s = %s$ (nhóm)." % (s1, n_ath, s1, n_ath // s1)),
        ("Nếu chia mỗi nhóm $%s$ người thì số nhóm thu được là số chẵn" if (n_ath // s2) % 2 == 1 else "Nếu chia mỗi nhóm $%s$ người thì số nhóm thu được là số lẻ" % (s2),
         "Ta có $%s : %s = %s$, là số %s." % (n_ath, s2, n_ath // s2, "lẻ" if (n_ath // s2) % 2 == 1 else "chẵn"))
    ]
    # Clean formatting of list_vdc false item cleanly:
    odd_or_even = "chẵn" if (n_ath // s2) % 2 == 1 else "lẻ"
    list_vdc[1] = (
        "Nếu chia mỗi nhóm $%s$ người thì số nhóm thu được là số %s" % (s2, odd_or_even),
        "Sai vì $%s : %s = %s$, là số %s." % (n_ath, s2, n_ath // s2, "lẻ" if (n_ath // s2) % 2 == 1 else "chẵn")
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
