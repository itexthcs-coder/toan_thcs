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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang17_p2_b3_c1_ds7(self):
    # Dạng 17: Ứng dụng Thiên văn học & Khoảng cách vũ trụ
    def fmt_dec(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    star_list = [
        ('Cận Tinh', Decimal('4.2')),
        ('Barnard', Decimal('6.0')),
        ('Wolf 359', Decimal('7.8')),
        ('Thiên Lang', Decimal('8.6')),
        ('Ross 154', Decimal('9.6')),
        ('Epsilon Eridani', Decimal('10.5')),
        ('Procyon', Decimal('11.4')),
        ('Tau Ceti', Decimal('11.9'))
    ]
    star_name, ly_dec = random.choice(star_list)
    ly_str = fmt_dec(ly_dec)
    raw_km_12 = ly_dec * Decimal('9.45')
    if raw_km_12 >= Decimal('100'):
        km_exp = 14
        km_coef = raw_km_12 / Decimal('100')
    else:
        km_exp = 13
        km_coef = raw_km_12 / Decimal('10')
    raw_km_12_str = fmt_dec(raw_km_12)
    km_coef_str = fmt_dec(km_coef)

    t_exp = random.choice([2, 3, 4])
    sum_exp = 5 + t_exp
    prod_exp = 5 * t_exp

    obj_name, obj_coef, obj_exp = random.choice([
        ('Mặt Trời', '1,5', 8),
        ('Sao Hỏa', '2,28', 8),
        ('Sao Mộc', '7,8', 8),
        ('Sao Hải Vương', '4,5', 9)
    ])

    noidungcauhoi = ('Ánh sáng di chuyển trong chân không với vận tốc khoảng $3 \\cdot 10^5\\text{ km/s}$. Biết một năm có khoảng $3,15 \\cdot 10^7\\text{ giây}$. Quãng đường ánh sáng đi được trong một năm gọi là $1\\text{ năm ánh sáng}$. Ngôi sao %s cách Trái Đất khoảng $%s\\text{ năm ánh sáng}$. Xét tính đúng sai của các khẳng định sau:' % (star_name, ly_str))

    # Mệnh đề a
    nb_da_1_d = '\\True Quãng đường ánh sáng đi được trong $10^{%s}\\text{ giây}$ là $3 \\cdot 10^{%s}\\text{ km}$' % (t_exp, sum_exp)
    nb_da_1_s = 'Quãng đường ánh sáng đi được trong $10^{%s}\\text{ giây}$ là $3 \\cdot 10^{%s}\\text{ km}$' % (t_exp, prod_exp)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Quãng đường ánh sáng đi được trong $10^{%s}\\text{ giây}$ là $(3 \\cdot 10^5) \\cdot 10^{%s} = 3 \\cdot 10^{5+%s} = 3 \\cdot 10^{%s}\\text{ km}$.' % (t_exp, t_exp, t_exp, sum_exp))

    # Mệnh đề b
    th_da_1_d = '\\True $1\\text{ năm ánh sáng}$ bằng khoảng $9,45 \\cdot 10^{12}\\text{ km}$'
    th_da_1_s = '$1\\text{ năm ánh sáng}$ bằng khoảng $9,45 \\cdot 10^{35}\\text{ km}$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('$1\\text{ năm ánh sáng}$ dài khoảng $(3 \\cdot 10^5) \\cdot (3,15 \\cdot 10^7) = (3 \\cdot 3,15) \\cdot (10^5 \\cdot 10^7) = 9,45 \\cdot 10^{12}\\text{ km}$.')

    # Mệnh đề c
    vd_da_1_d = '\\True Khoảng cách từ ngôi sao %s đến Trái Đất bằng khoảng $%s \\cdot 10^{%s}\\text{ km}$' % (star_name, km_coef_str, km_exp)
    vd_da_1_s = 'Khoảng cách từ ngôi sao %s đến Trái Đất bằng khoảng $%s \\cdot 10^{%s}\\text{ km}$' % (star_name, km_coef_str, km_exp - 1)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Khoảng cách từ ngôi sao %s đến Trái Đất là $%s \\cdot 9,45 \\cdot 10^{12} = %s \\cdot 10^{12} = %s \\cdot 10^{%s}\\text{ km}$.'
                    % (star_name, ly_str, raw_km_12_str, km_coef_str, km_exp))

    # Mệnh đề d
    vdc_da_1_d = '\\True Khoảng cách từ Trái Đất đến %s khoảng $%s \\cdot 10^{%s}\\text{ km}$, nhỏ hơn $1\\text{ năm ánh sáng}$' % (obj_name, obj_coef, obj_exp)
    vdc_da_1_s = 'Khoảng cách từ Trái Đất đến %s khoảng $%s \\cdot 10^{%s}\\text{ km}$, lớn hơn $1\\text{ năm ánh sáng}$' % (obj_name, obj_coef, obj_exp)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Vì $10^{%s} < 10^{12}$ nên $%s \\cdot 10^{%s} < 9,45 \\cdot 10^{12}$, tức là khoảng cách từ Trái Đất đến %s nhỏ hơn $1\\text{ năm ánh sáng}$.' % (obj_exp, obj_coef, obj_exp, obj_name))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
            break

    combined = list(zip(answers, [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers[0]) + '}\n' +
               '{' + str(shuffled_answers[1]) + '}\n' +
               '{' + str(shuffled_answers[2]) + '}\n' +
               '{' + str(shuffled_answers[3]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions[0]) + '\\\\\n' +
               '\\item ' + str(shuffled_solutions[1]) + '\\\\\n' +
               '\\item ' + str(shuffled_solutions[2]) + '\\\\\n' +
               '\\item ' + str(shuffled_solutions[3]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
