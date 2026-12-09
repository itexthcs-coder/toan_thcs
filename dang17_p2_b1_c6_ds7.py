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

def fmt_vn(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\frac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\frac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_int_vn(n):
    s = f"{int(n):,}".replace(",", "\\,")
    return s

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang17_p2_b1_c6_ds7(self):
    # Dạng 17: Ứng dụng trong kĩ thuật xây dựng (Pha trộn vữa bê tông)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ratio_cat = random.choice([3, 4])
        n_bao = random.choice([12, 15, 16, 18, 20])
        v_bao = Decimal('0.035')
        v_xm = Decimal(n_bao) * v_bao
        v_cat = v_xm * Decimal(ratio_cat)
        v_cat_short = Decimal('1.2')
        while v_cat_short >= v_cat:
            v_cat_short = Decimal('1.0')

        str_vbao = fmt_vn(v_bao)
        str_vxm = fmt_vn(v_xm)
        str_vcat = fmt_vn(v_cat)
        str_vshort = fmt_vn(v_cat_short)

        noidungcauhoi = (
            '''Để trộn vữa xây trát theo tiêu chuẩn kĩ thuật, người thợ xây trộn xi măng và cát vàng theo tỉ lệ thể tích được cho trong bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
Thành phần vật liệu & Xi măng & Cát vàng \\\\
\\hline
Tỉ lệ thể tích & $1$ phần & $%s$ phần \\\\
\\hline
\\end{tabular}
\\end{center}
Trong một buổi sáng, đội thợ đã dùng hết $%s$ bao xi măng (mỗi bao có thể tích $%s\\text{ m}^3$). Xét tính đúng sai của các khẳng định sau:'''
            % (ratio_cat, n_bao, str_vbao)
        )

        nb_da_1_d = '\\True Tỉ số giữa thể tích xi măng và thể tích cát vàng cần dùng là $\\frac{1}{%s}$' % ratio_cat
        nb_da_1_s = 'Tỉ số giữa thể tích xi măng và thể tích cát vàng cần dùng là $\\frac{%s}{1}$' % ratio_cat
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Theo bảng tỉ lệ pha trộn, cứ $1$ phần thể tích xi măng thì trộn với $%s$ phần thể tích cát vàng nên tỉ số giữa thể tích xi măng và thể tích cát vàng là $\\frac{1}{%s}$.'''
            % (ratio_cat, ratio_cat)
        )

        th_da_1_d = '\\True Tổng thể tích xi măng đội thợ đã dùng là $%s\\text{ m}^3$' % str_vxm
        th_da_1_s = 'Tổng thể tích xi măng đội thợ đã dùng là $%s\\text{ m}^3$' % fmt_vn(v_xm * Decimal(10))
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Tổng thể tích của $%s$ bao xi măng đã dùng là $%s \\cdot %s = %s\\text{ (m}^3\\text{)}$.'''
            % (n_bao, n_bao, str_vbao, str_vxm)
        )

        vd_da_1_d = '\\True Thể tích cát vàng cần dùng để trộn hết lượng xi măng trên là $%s\\text{ m}^3$' % str_vcat
        vd_da_1_s = 'Thể tích cát vàng cần dùng để trộn hết lượng xi măng trên là $%s\\text{ m}^3$' % fmt_vn(v_cat + Decimal('0.5'))
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Gọi $x\\text{ (m}^3\\text{)}$ là thể tích cát vàng cần dùng. Ta có tỉ lệ thức $\\frac{%s}{x} = \\frac{1}{%s} \\Rightarrow x = %s \\cdot %s = %s\\text{ (m}^3\\text{)}$.'''
            % (str_vxm, ratio_cat, str_vxm, ratio_cat, str_vcat)
        )

        vdc_da_1_d = '\\True Nếu chủ nhà chỉ cung cấp $%s\\text{ m}^3$ cát vàng thì đội thợ không đủ cát để trộn đúng tỉ lệ cho toàn bộ $%s$ bao xi măng' % (str_vshort, n_bao)
        vdc_da_1_s = 'Nếu chủ nhà chỉ cung cấp $%s\\text{ m}^3$ cát vàng thì đội thợ vẫn trộn đủ tỉ lệ chuẩn cho toàn bộ $%s$ bao xi măng' % (str_vshort, n_bao)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Lượng cát vàng tối thiểu cần để trộn hết $%s$ bao xi măng là $%s\\text{ m}^3$. Vì $%s < %s$ nên lượng cát được cung cấp không đủ để trộn đúng tỉ lệ chuẩn cho toàn bộ số xi măng trên.'''
            % (n_bao, str_vcat, str_vshort, str_vcat)
        )

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            if 1 <= count_true_answers([nb_da_1, th_da_1, vd_da_1, vdc_da_1]) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)
        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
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
