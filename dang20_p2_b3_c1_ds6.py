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

def bt_dang20_p2_b3_c1_ds6(self):
    h_min = 120
    h_max = 155
    # 4 bạn: Nam (118 - quá thấp), Lan (120 - đúng biên dưới!), Minh (142 - ở giữa), Hùng (158 - quá cao)
    h_nam = random.choice([116, 118, 119])
    h_minh = random.randint(132, 148)
    h_hung = random.choice([156, 158, 160])

    noidungcauhoi = ('Một trò chơi ở công viên quy định người tham gia phải có chiều cao $h$ (tính bằng $\\text{cm}$, là số tự nhiên) thỏa mãn đồng thời $h \\ge %s$ và $h \\le %s$ (tức $%s \\le h \\le %s$). Chiều cao của bốn bạn Nam, Lan, Minh, Hùng lần lượt là $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$.' % (h_min, h_max, h_min, h_max, h_nam, h_min, h_minh, h_hung))

    list_nb_da_1 = [
        '\\True Bạn Nam cao $%s\\text{ cm}$ không đủ điều kiện tham gia trò chơi vì $%s < %s$' % (h_nam, h_nam, h_min),
        'Bạn Hùng cao $%s\\text{ cm}$ được phép tham gia vì $%s \\ge %s$' % (h_hung, h_hung, h_min),
    ]
    loigiai_nb_1 = ('Bạn Nam ($%s < %s$) không đạt chiều cao tối thiểu; bạn Hùng ($%s > %s$) vượt quá chiều cao tối đa nên cả hai đều không được tham gia.' % (h_nam, h_min, h_hung, h_max))

    list_th_da_1 = [
        '\\True Bạn Lan cao đúng $%s\\text{ cm}$ vẫn được phép tham gia trò chơi vì kí hiệu $h \\ge %s$ cho phép trường hợp $h = %s$' % (h_min, h_min, h_min),
        'Bạn Lan cao đúng $%s\\text{ cm}$ không được tham gia vì chiều cao chưa lớn hơn hẳn $%s\\text{ cm}$' % (h_min, h_min),
    ]
    loigiai_th_1 = ('Điều kiện $h \\ge %s$ nghĩa là $h > %s$ hoặc $h = %s$, nên bạn Lan cao $%s\\text{ cm}$ hoàn toàn hợp lệ.' % (h_min, h_min, h_min, h_min))

    list_vd_da_1 = [
        '\\True Trong bốn bạn đã cho, chỉ có đúng $2$ bạn (Lan và Minh) đủ điều kiện tham gia trò chơi',
        'Trong bốn bạn đã cho, có $3$ bạn đủ điều kiện tham gia trò chơi',
    ]
    loigiai_vd_1 = ('Chỉ có Lan ($%s\\text{ cm}$) và Minh ($%s\\text{ cm}$) thỏa mãn $%s \\le h \\le %s$, tức $2$ bạn đủ điều kiện.' % (h_min, h_minh, h_min, h_max))

    list_vdc_da_1 = [
        '\\True Tập hợp tất cả các chiều cao hợp lệ (số tự nhiên $\\text{cm}$) từ $%s\\text{ cm}$ đến $%s\\text{ cm}$ có đúng $%s$ giá trị' % (h_min, h_max, h_max - h_min + 1),
        'Bạn Nam cần cao thêm ít nhất $%s\\text{ cm}$ nữa mới đủ điều kiện tham gia' % (h_min - h_nam + 1),
    ]
    loigiai_vdc_1 = ('Số lượng các số tự nhiên $h$ thỏa mãn $%s \\le h \\le %s$ là $%s - %s + 1 = %s$ giá trị (và Nam chỉ cần cao thêm ít nhất $%s - %s = %s\\text{ cm}$ để đạt mốc $%s\\text{ cm}$).' % (h_min, h_max, h_max, h_min, h_max - h_min + 1, h_min, h_nam, h_min - h_nam, h_min))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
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
