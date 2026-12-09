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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang19_p2_b2_c6_ds7(self):
    # Dạng 19: Thực tế - Quản lý tài chính cá nhân & Kế hoạch chi tiêu
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m1, m2, m3 = 5, 3, 2
        k = random.randint(2, 4)
        chi_tieu = m1 * k
        tiet_kiem = m2 * k
        dau_tu = m3 * k
        hieu_cd = chi_tieu - dau_tu
        tong_thu = chi_tieu + tiet_kiem + dau_tu
        thu_moi = 25
        tk_moi_str = '7,5'

        bang_minh_hoa = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Khoản mục} & Chi tiêu thiết yếu & Tiết kiệm & Đầu tư phát triển \\\\\n'
            '\\hline\n'
            '\\textbf{Tỉ lệ phân bổ} & $%s$ & $%s$ & $%s$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (m1, m2, m3)

        noidungcauhoi = ('''Chị Lan chia tổng thu nhập hàng tháng của mình thành ba khoản: Chi tiêu thiết yếu, Tiết kiệm và Đầu tư phát triển bản thân theo tỉ lệ $%s : %s : %s$. Trong tháng 10, số tiền chị Lan dành cho Chi tiêu thiết yếu nhiều hơn số tiền Đầu tư phát triển bản thân là $%s$ triệu đồng.\n%s''' % (m1, m2, m3, hieu_cd, bang_minh_hoa))

        nb_da_1_d = '\\True Gọi số tiền của ba khoản lần lượt là $x, y, z$ (triệu đồng), ta có $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$ và $x - z = %s$' % (m1, m2, m3, hieu_cd)
        nb_da_1_s = 'Gọi số tiền của ba khoản lần lượt là $x, y, z$ (triệu đồng), ta có $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$ và $x - y = %s$' % (m1, m2, m3, hieu_cd)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Các khoản tiền tỉ lệ với $%s; %s; %s$ và khoản Chi tiêu nhiều hơn Đầu tư $%s$ triệu đồng nên $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$ và $x - z = %s$.''' % (m1, m2, m3, hieu_cd, m1, m2, m3, hieu_cd))

        th_da_1_d = '\\True Số tiền chị Lan dành cho khoản Tiết kiệm trong tháng 10 là $%s$ triệu đồng' % tiet_kiem
        th_da_1_s = 'Số tiền chị Lan dành cho khoản Tiết kiệm trong tháng 10 là $%s$ triệu đồng' % (tiet_kiem + 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Áp dụng tính chất dãy tỉ số bằng nhau: $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s} = \\frac{x - z}{%s - %s} = \\frac{%s}{3} = %s$. Suy ra khoản Tiết kiệm là $y = %s \\cdot %s = %s$ (triệu đồng).''' % (m1, m2, m3, m1, m3, hieu_cd, k, k, m2, tiet_kiem))

        vd_da_1_d = '\\True Tổng thu nhập tháng 10 của chị Lan là $%s$ triệu đồng' % tong_thu
        vd_da_1_s = 'Tổng thu nhập tháng 10 của chị Lan là $%s$ triệu đồng' % (tong_thu + 5)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Tổng thu nhập tháng 10 của chị Lan là $x + y + z = %s \\cdot (5 + 3 + 2) = %s \\cdot 10 = %s$ (triệu đồng).''' % (k, k, tong_thu))

        vdc_da_1_d = '\\True Nếu tháng 11 tổng thu nhập tăng lên $%s$ triệu đồng và giữ nguyên tỉ lệ chia thì khoản Tiết kiệm sẽ là $%s$ triệu đồng' % (thu_moi, tk_moi_str)
        vdc_da_1_s = 'Nếu tháng 11 tổng thu nhập tăng lên $%s$ triệu đồng và giữ nguyên tỉ lệ chia thì khoản Tiết kiệm sẽ là $7$ triệu đồng' % thu_moi
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Với tổng thu nhập $%s$ triệu đồng chia thành $10$ phần, mỗi phần bằng $2,5$ triệu đồng, nên khoản Tiết kiệm ($3$ phần) là $3 \\cdot 2,5 = %s$ (triệu đồng).''' % (thu_moi, tk_moi_str))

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

        list_nb_1, list_nb_2 = [nb_da_1], [loigiai_nb_1]
        combined_nb = list(zip(list_nb_1, list_nb_2))
        random.shuffle(combined_nb)
        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)

        list_th_1, list_th_2 = [th_da_1], [loigiai_th_1]
        combined_th = list(zip(list_th_1, list_th_2))
        random.shuffle(combined_th)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)

        list_vd_1, list_vd_2 = [vd_da_1], [loigiai_vd_1]
        combined_vd = list(zip(list_vd_1, list_vd_2))
        random.shuffle(combined_vd)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)

        list_vdc_1, list_vdc_2 = [vdc_da_1], [loigiai_vdc_1]
        combined_vdc = list(zip(list_vdc_1, list_vdc_2))
        random.shuffle(combined_vdc)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
