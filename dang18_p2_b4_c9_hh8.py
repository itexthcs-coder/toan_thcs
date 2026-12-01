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

def fmt_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

def fmt_num(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        d = Decimal(str(val)).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP).normalize()
        s = format(d, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    d = Decimal(str(val)).normalize()
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')
def bt_dang18_p2_b4_c9_hh8(self):
    # Dạng 18: Ứng dụng chiếu sáng sân khấu và tính chiều cao bóng trên tường
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        OA = 4
        OB = 12
        AB = OB - OA
        h_nguoi = random.choice([1.6, 1.7, 1.75, 1.8])
        h_bong = h_nguoi * 3
        h_bong_moi = h_nguoi * 2
        giam = h_bong - h_bong_moi
        h_nguoi_str = fmt_num(h_nguoi)
        h_bong_str = fmt_num(h_bong)
        giam_str = fmt_num(giam)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (2,0);\n'
            '\\coordinate (C) at (2,1.2);\n'
            '\\coordinate (B) at (6,0);\n'
            '\\coordinate (D) at (6,3.6);\n'
            '\\draw[line width=1pt] (O)--(B)--(D)--cycle (A)--(C);\n'
            '\\draw[line width=1pt] (2,0.22)--(2.22,0.22)--(2.22,0);\n'
            '\\draw[line width=1pt] (5.78,0)--(5.78,0.22)--(6,0.22);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (C) circle (1pt) node[above left] {$C$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một đèn pha sân khấu đặt trên mặt đất tại điểm $O$ chiếu sáng vuông góc về phía một bức tường thẳng đứng cách đèn $OB = %s\\text{ m}$. Một diễn viên cao $AC = %s\\text{ m}$ đứng giữa đèn và tường tại vị trí $A$ cách đèn $OA = %s\\text{ m}$ (coi diễn viên đứng thẳng đứng vuông góc với mặt đất, bóng của đỉnh đầu in tại điểm $D$ trên tường).%s'''
            % (OB, h_nguoi_str, OA, hinh_ve)
        )

        nb_da_1_d = '\\True Mô hình bài toán tạo ra hai tam giác vuông $\\triangle OAC \\backsim \\triangle OBD$ theo trường hợp góc nhọn'
        nb_da_1_s = 'Mô hình bài toán tạo ra hai tam giác vuông $\\triangle OAC \\backsim \\triangle ODB$ theo trường hợp góc nhọn'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        th_da_1_d = '\\True Khoảng cách từ diễn viên đến bức tường là $%s\\text{ m}$' % AB
        th_da_1_s = 'Khoảng cách từ diễn viên đến bức tường là $%s\\text{ m}$' % (AB + 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        vd_da_1_d = '\\True Chiều cao bóng $BD$ của diễn viên in trên bức tường là $%s\\text{ m}$' % h_bong_str
        vd_da_1_s = 'Chiều cao bóng $BD$ của diễn viên in trên bức tường là $%s\\text{ m}$' % fmt_num(h_bong - h_nguoi)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        vdc_da_1_d = '\\True Nếu diễn viên tiến lại gần bức tường thêm $2\\text{ m}$ thì chiều cao bóng trên tường sẽ giảm đi $%s\\text{ m}$' % giam_str
        vdc_da_1_s = 'Nếu diễn viên tiến lại gần bức tường thêm $2\\text{ m}$ thì chiều cao bóng trên tường sẽ giảm đi $%s\\text{ m}$' % fmt_num(giam + 0.5)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

        loigiai_nb_1 = (
            '''Xét hai tam giác vuông $\\triangle OAC$ (vuông tại $A$) và $\\triangle OBD$ (vuông tại $B$) có góc nhọn $\\widehat{O}$ chung. \\\\ Suy ra $\\triangle OAC \\backsim \\triangle OBD$ (một cặp góc nhọn bằng nhau).'''
        )
        loigiai_th_1 = (
            '''Khoảng cách từ diễn viên đến bức tường là $AB = OB - OA = %s - %s = %s\\text{ m}$.'''
            % (OB, OA, AB)
        )
        loigiai_vd_1 = (
            '''Vì $\\triangle OAC \\backsim \\triangle OBD$ nên $\\frac{BD}{AC} = \\frac{OB}{OA} = \\frac{%s}{%s} = 3$. \\\\ Suy ra chiều cao bóng trên tường là $BD = 3 \\cdot AC = 3 \\cdot %s = %s\\text{ m}$.'''
            % (OB, OA, h_nguoi_str, h_bong_str)
        )
        loigiai_vdc_1 = (
            '''Khi diễn viên tiến lại gần tường thêm $2\\text{ m}$, khoảng cách từ diễn viên đến đèn là $OA^\\prime} = 4 + 2 = 6\\text{ m}$. \\\\ Chiều cao bóng mới là $BD^\\prime} = %s \\cdot \\frac{12}{6} = %s\\text{ m}$. \\\\ Vậy chiều cao bóng giảm đi $%s - %s = %s\\text{ m}$.'''
            % (h_nguoi_str, fmt_num(h_bong_moi), h_bong_str, fmt_num(h_bong_moi), giam_str)
        )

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

        content = (
            '\\begin{minipage}{\\textwidth} \n'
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
            '\\end{ex}\n \\end{minipage}\n\n'
        )
        return content
