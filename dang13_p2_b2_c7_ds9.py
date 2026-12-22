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
### CÔNG CỤ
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


def bt_dang13_p2_b2_c7_ds9(self):
    while True:
        n0, add_n = random.choice([(40, 10), (30, 10), (45, 5), (35, 15)])
        n1 = n0 + add_n
        step = 100 // math.gcd(n0, 100)
        pT = random.choice([p for p in range(15, 36, step)])
        pK = random.choice([p for p in range(40, 61, step)])
        pC = random.choice([p for p in range(5, 16, step)])
        pD = 100 - (pT + pK + pC)
        if not (10 <= pD <= 30):
            continue
        nT = (n0 * pT) // 100
        nC = (n0 * pC) // 100
        add_T = random.randint(2, add_n - 2)
        rem = add_n - add_T
        add_K = random.randint(1, rem - 1)
        add_D = rem - add_K
        new_T = nT + add_T
        if (new_T * 100) % n1 != 0 or (nC * 100) % n1 != 0:
            continue
        new_pT = (new_T * 100) // n1
        new_pC = (nC * 100) // n1
        if new_pT != pT and new_pC != pC:
            break

    nT_sai = nT + random.choice([-2, 2])
    new_T_sai = new_T + random.choice([-2, 2])

    noidungcauhoi = ('Kết quả xếp loại học lực học kì I của lớp $9\\text{A}$ gồm $%s$ học sinh có bảng tần số tương đối: Tốt ($%s\\%%$), Khá ($%s\\%%$), Đạt ($%s\\%%$), Chưa đạt ($%s\\%%$). Sang đầu học kì II, lớp nhận thêm $%s$ học sinh chuyển đến, trong đó có $%s$ bạn xếp loại Tốt, $%s$ bạn xếp loại Khá và $%s$ bạn xếp loại Đạt. Xét tính đúng sai của các khẳng định sau:'
                     % (n0, pT, pK, pD, pC, add_n, add_T, add_K, add_D))

    nb_da_1_d = '\\True Ở học kì I, lớp $9\\text{A}$ có $%s$ học sinh xếp loại Tốt và $%s$ học sinh xếp loại Chưa đạt' % (nT, nC)
    nb_da_1_s = 'Ở học kì I, lớp $9\\text{A}$ có $%s$ học sinh xếp loại Tốt và $%s$ học sinh xếp loại Chưa đạt' % (nT_sai, nC)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Sau khi nhận thêm học sinh mới, tổng số học sinh của lớp $9\\text{A}$ là $%s$ em và có $%s$ em xếp loại Tốt' % (n1, new_T)
    th_da_1_s = 'Sau khi nhận thêm học sinh mới, tổng số học sinh của lớp $9\\text{A}$ là $%s$ em và có $%s$ em xếp loại Tốt' % (n1, new_T_sai)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Tần số tương đối của học sinh xếp loại Tốt sau khi nhận thêm học sinh mới thay đổi thành $%s\\%%$' % new_pT
    vd_da_1_s = 'Tần số tương đối của học sinh xếp loại Tốt sau khi nhận thêm học sinh mới vẫn giữ nguyên là $%s\\%%$' % pT
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Tần số tương đối của học sinh xếp loại Chưa đạt giảm xuống còn $%s\\%%$' % new_pC
    vdc_da_1_s = 'Tần số tương đối của học sinh xếp loại Chưa đạt vẫn giữ nguyên là $%s\\%%$' % pC
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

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

    loigiai_nb_1 = ('Đúng. Ở học kì I, số học sinh loại Tốt là $%s \\cdot %s\\%% = %s$ em; số học sinh loại Chưa đạt là $%s \\cdot %s\\%% = %s$ em.' % (n0, pT, nT, n0, pC, nC)) if '\\True' in nb_da_1 else ('Sai. Ở học kì I, số học sinh loại Tốt là $%s \\cdot %s\\%% = %s$ em (không phải $%s$ em); loại Chưa đạt là $%s$ em.' % (n0, pT, nT, nT_sai, nC))
    loigiai_th_1 = ('Đúng. Tổng số học sinh mới của lớp là $%s + %s = %s$ em, trong đó số học sinh loại Tốt là $%s + %s = %s$ em.' % (n0, add_n, n1, nT, add_T, new_T)) if '\\True' in th_da_1 else ('Sai. Tổng số học sinh mới là $%s + %s = %s$ em, số học sinh loại Tốt là $%s + %s = %s$ em (không phải $%s$ em).' % (n0, add_n, n1, nT, add_T, new_T, new_T_sai))
    loigiai_vd_1 = ('Đúng. Tần số tương đối mới của loại Tốt là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (new_T, n1, new_pT)) if '\\True' in vd_da_1 else ('Sai. Tần số tương đối mới của loại Tốt là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%% \\ne %s\\%%$.' % (new_T, n1, new_pT, pT))
    loigiai_vdc_1 = ('Đúng. Số học sinh Chưa đạt vẫn là $%s$ em trên tổng số $%s$ học sinh nên tần số tương đối giảm xuống còn $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (nC, n1, nC, n1, new_pC)) if '\\True' in vdc_da_1 else ('Sai. Số học sinh Chưa đạt vẫn là $%s$ em trên tổng số $%s$ học sinh nên tần số tương đối giảm xuống còn $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (nC, n1, nC, n1, new_pC))

    list_nb_2 = [loigiai_nb_1]
    list_th_2 = [loigiai_th_1]
    list_vd_2 = [loigiai_vd_1]
    list_vdc_2 = [loigiai_vdc_1]

    list_nb_1, list_th_1, list_vd_1, list_vdc_1 = [nb_da_1], [th_da_1], [vd_da_1], [vdc_da_1]
    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))
    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
