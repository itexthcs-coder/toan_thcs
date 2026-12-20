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

def bt_dang17_p2_b1_c1_ds6(self):
    words = [
        ('NHA TRANG', ['N', 'H', 'A', 'T', 'R', 'G'], ['N', 'H', 'A', 'T', 'R', 'A', 'N', 'G'], 'B'),
        ('ĐIỆN BIÊN PHỦ', ['Đ', 'I', 'Ê', 'N', 'B', 'P', 'H', 'U'], ['Đ', 'I', 'Ệ', 'N', 'B', 'I', 'Ê', 'N', 'P', 'H', 'Ủ'], 'K'),
        ('ĐÀ LẠT', ['Đ', 'A', 'L', 'T'], ['Đ', 'À', 'L', 'Ạ', 'T'], 'M'),
        ('HỘI AN', ['H', 'Ô', 'I', 'A', 'N'], ['H', 'Ộ', 'I', 'A', 'N'], 'K'),
    ]
    # Chọn các từ không phân biệt dấu thanh hoặc dùng cụm từ viết hoa không dấu thanh để học sinh lớp 6 khỏi băn khoăn Ạ vs A!
    # Dùng các từ không có dấu thanh hoặc ghi rõ "không phân biệt dấu thanh, chỉ tính chữ cái":
    # Tốt nhất chọn các cụm viết hoa rõ ràng như: 'NHA TRANG', 'SA PA', 'TAM ĐẢO', 'MŨI NÉ' hoặc ghi rõ dùng NHA TRANG, VỊNH HẠ LONG...
    # Thực tế ở SGK KNTT tr.7 viết NHA TRANG -> {N; H; A; T; R; G} (6 chữ cái)
    configs = [
        ('NHA TRANG', ['N', 'H', 'A', 'T', 'R', 'G'], 'A', 'K', 6, 8),
        ('CAM RANH', ['C', 'A', 'M', 'R', 'N', 'H'], 'A', 'B', 6, 7),
        ('SA PA', ['S', 'A', 'P'], 'S', 'N', 3, 4),
    ]
    word, uniq, in_ch, out_ch, cnt_uniq, cnt_raw = random.choice(configs)
    s_uniq = '; '.join(uniq)
    raw_letters = [ch for ch in word if ch != ' ']
    s_raw = '; '.join(raw_letters)

    noidungcauhoi = ('Bạn Nam muốn viết tập hợp $L$ gồm các chữ cái (không tính dấu thanh) có mặt trong cụm từ ``%s\'\'. Xét tính đúng sai của các phát biểu sau:' % word)

    list_nb_da_1 = [
        '\\True Chữ cái $\\text{%s} \\in L$ và chữ cái $\\text{%s} \\notin L$' % (in_ch, out_ch),
        'Chữ cái $\\text{%s} \\in L$' % out_ch,
    ]
    loigiai_nb_1 = ('Chữ cái %s có mặt trong cụm từ ``%s\'\' nên $\\text{%s} \\in L$; còn chữ cái %s không xuất hiện nên $\\text{%s} \\notin L$.' % (in_ch, word, in_ch, out_ch, out_ch))

    list_th_da_1 = [
        '\\True Nếu bạn Nam viết $L = \\{%s\\}$ là sai vì có chữ cái bị lặp lại' % s_raw,
        'Nếu bạn Nam viết $L = \\{%s\\}$ là hoàn toàn đúng' % s_raw,
    ]
    loigiai_th_1 = ('Trong liệt kê tập hợp, mỗi phần tử chỉ được viết một lần, nên việc viết lại các chữ cái xuất hiện nhiều lần là sai quy tắc.')

    list_vd_da_1 = [
        '\\True Cách viết đúng là $L = \\{%s\\}$' % s_uniq,
        'Cách viết đúng là $L = \\{%s\\}$' % ('; '.join(uniq[:-1])),
    ]
    loigiai_vd_1 = ('Liệt kê mỗi chữ cái một lần, ta được $L = \\{%s\\}$.' % s_uniq)

    list_vdc_da_1 = [
        '\\True Tập hợp $L$ có đúng $%s$ phần tử (ít hơn tổng số $%s$ chữ cái ghi trong cụm từ)' % (cnt_uniq, cnt_raw),
        'Tập hợp $L$ có đúng $%s$ phần tử' % cnt_raw,
    ]
    loigiai_vdc_1 = ('Cụm từ ``%s\'\' gồm $%s$ lượt chữ cái, nhưng sau khi bỏ các chữ cái lặp lại thì tập $L$ chỉ có $%s$ phần tử.' % (word, cnt_raw, cnt_uniq))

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
