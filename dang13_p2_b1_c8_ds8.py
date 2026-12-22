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


def bt_dang13_p2_b1_c8_ds8(self):
    # Dạng 13: Chọn ngẫu nhiên một tháng trong năm dương lịch
    days_31 = [1, 3, 5, 7, 8, 10, 12]
    days_30 = [4, 6, 9, 11]

    noidungcauhoi = ('Chọn ngẫu nhiên một tháng trong năm dương lịch.')

    # Nhận biết
    nb_wrong = random.choice([10, 11, 13])
    nb_da_1_d = '\\True Có $12$ kết quả có thể của hành động này'
    nb_da_1_s = 'Có $%s$ kết quả có thể của hành động này' % nb_wrong
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Một năm dương lịch có $12$ tháng (từ tháng $1$ đến tháng $12$) nên có $12$ kết quả có thể.')

    # Thông hiểu
    th_cases = [
        ('có đúng $30$ ngày', 4, 5, 'Các tháng có đúng $30$ ngày trong năm là tháng $4; 6; 9; 11$. Vậy có $4$ kết quả thuận lợi.'),
        ('có $31$ ngày', 7, 6, 'Các tháng có $31$ ngày gồm tháng $1; 3; 5; 7; 8; 10; 12$. Vậy có $7$ kết quả thuận lợi.'),
        ('có $28$ hoặc $29$ ngày', 1, 2, 'Chỉ có tháng $2$ có $28$ hoặc $29$ ngày. Vậy có $1$ kết quả thuận lợi.'),
        ('có ít nhất $30$ ngày', 11, 10, 'Trừ tháng $2$, tất cả $11$ tháng còn lại đều có $30$ hoặc $31$ ngày. Vậy có $11$ kết quả thuận lợi.')
    ]
    th_desc, th_true_cnt, th_false_cnt, loigiai_th_1 = random.choice(th_cases)
    th_da_1_d = '\\True Biến cố \\textit{``Tháng được chọn %s\'\'} có $%s$ kết quả thuận lợi' % (th_desc, th_true_cnt)
    th_da_1_s = 'Biến cố \\textit{``Tháng được chọn %s\'\'} có $%s$ kết quả thuận lợi' % (th_desc, th_false_cnt)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    # Vận dụng 1
    vd_cases = [
        ('là số chẵn', 6, 5, 'Các tháng chẵn là tháng $2; 4; 6; 8; 10; 12$. Vậy có $6$ kết quả thuận lợi.'),
        ('là số lẻ', 6, 7, 'Các tháng lẻ là tháng $1; 3; 5; 7; 9; 11$. Vậy có $6$ kết quả thuận lợi.'),
        ('chia hết cho $3$', 4, 3, 'Các tháng chia hết cho $3$ là tháng $3; 6; 9; 12$. Vậy có $4$ kết quả thuận lợi.'),
        ('là số nguyên tố', 5, 4, 'Các tháng là số nguyên tố gồm tháng $2; 3; 5; 7; 11$. Vậy có $5$ kết quả thuận lợi.')
    ]
    vd_desc, vd_true_cnt, vd_false_cnt, loigiai_vd_1 = random.choice(vd_cases)
    vd_da_1_d = '\\True Số kết quả thuận lợi cho biến cố \\textit{``Số thứ tự của tháng được chọn %s\'\'} là $%s$' % (vd_desc, vd_true_cnt)
    vd_da_1_s = 'Số kết quả thuận lợi cho biến cố \\textit{``Số thứ tự của tháng được chọn %s\'\'} là $%s$' % (vd_desc, vd_false_cnt)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    # Vận dụng 2
    quy_list = [
        ('Quý I (tháng $1; 2; 3$)', [1, 2, 3]),
        ('Quý II (tháng $4; 5; 6$)', [4, 5, 6]),
        ('Quý III (tháng $7; 8; 9$)', [7, 8, 9]),
        ('Quý IV (tháng $10; 11; 12$)', [10, 11, 12])
    ]
    ten_quy, q_months = random.choice(quy_list)
    day_target = random.choice([30, 31])
    if day_target == 31:
        matched = [m for m in q_months if m in days_31]
    else:
        matched = [m for m in q_months if m in days_30]
    so_matched = len(matched)
    wrong_matched = 3 if so_matched != 3 else 2
    if so_matched == 1:
        str_matched = 'tháng $%s$' % matched[0]
    else:
        str_matched = ' và '.join('tháng $%s$' % m for m in matched)
    vdc_da_1_d = '\\True Biến cố \\textit{``Tháng được chọn thuộc %s và có $%s$ ngày\'\'} có $%s$ kết quả thuận lợi' % (ten_quy, day_target, so_matched)
    vdc_da_1_s = 'Biến cố \\textit{``Tháng được chọn thuộc %s và có $%s$ ngày\'\'} có $%s$ kết quả thuận lợi' % (ten_quy, day_target, wrong_matched)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Trong %s, tháng có $%s$ ngày là %s. Vậy có $%s$ kết quả thuận lợi.' % (ten_quy, day_target, str_matched, so_matched))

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

    content = ('\\begin{minipage}{\\textwidth} \n'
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
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
