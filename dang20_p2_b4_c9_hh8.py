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
def bt_dang20_p2_b4_c9_hh8(self):
    # Dạng 20: Ứng dụng đường trượt Zipline / cáp treo giữa hai trụ đỡ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([1, 2])
        chenh_cao = 15 * k
        ngang = 20 * k
        tong_cap = 25 * k
        h_thap = 11 * k
        h_cao = h_thap + chenh_cao
        da_truot = 10 * k
        kc_ngang_cabin = 8 * k
        ha_thap = 6 * k
        do_cao_cabin = h_cao - ha_thap

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (A) at (0,3.6);\n'
            '\\coordinate (E) at (4,0);\n'
            '\\coordinate (B) at (4,1.6);\n'
            '\\coordinate (H) at (0,1.6);\n'
            '\\coordinate (M) at ($(A)!0.4!(B)$);\n'
            '\\coordinate (K) at (0,2.8);\n'
            '\\draw[line width=1pt] (D)--(A) (E)--(B) (D)--(E) (A)--(B);\n'
            '\\draw[line width=1pt, dashed] (H)--(B) (K)--(M);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\\fill (H) circle (1pt) node[left] {$H$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\fill (K) circle (1pt) node[left] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Trong một khu du lịch sinh thái, người ta căng một sợi cáp thẳng $AB$ nối từ đỉnh $A$ của một trụ tháp cao $AD = %s\\text{ m}$ xuống đỉnh $B$ của một trụ đỡ thấp hơn cao $BE = %s\\text{ m}$. Khoảng cách theo phương ngang giữa hai chân trụ là $DE = %s\\text{ m}$. Một cabin trượt từ đỉnh $A$ xuống đến điểm $M$ được quãng đường $AM = %s\\text{ m}$ dọc theo dây cáp thì dừng lại để du khách ngắm cảnh (kẻ $BH \\perp AD$ tại $H$ và $MK \\perp AD$ tại $K$).%s'''
            % (h_cao, h_thap, ngang, da_truot, hinh_ve)
        )

        nb_da_1_d = '\\True Độ chênh lệch chiều cao $AH$ giữa hai đỉnh trụ là $%s\\text{ m}$' % chenh_cao
        nb_da_1_s = 'Độ chênh lệch chiều cao $AH$ giữa hai đỉnh trụ là $%s\\text{ m}$' % (chenh_cao + 3)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        th_da_1_d = '\\True Tổng chiều dài sợi cáp $AB$ nối hai đỉnh trụ là $%s\\text{ m}$' % tong_cap
        th_da_1_s = 'Tổng chiều dài sợi cáp $AB$ nối hai đỉnh trụ là $%s\\text{ m}$' % (tong_cap + 5)
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        vd_da_1_d = '\\True Khi cabin dừng lại, khoảng cách theo phương ngang $MK$ từ cabin đến trụ cao là $%s\\text{ m}$' % kc_ngang_cabin
        vd_da_1_s = 'Khi cabin dừng lại, khoảng cách theo phương ngang $MK$ từ cabin đến trụ cao là $%s\\text{ m}$' % (kc_ngang_cabin + 2)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        vdc_da_1_d = '\\True Độ cao của cabin so với mặt đất tại vị trí dừng lại là $%s\\text{ m}$' % do_cao_cabin
        vdc_da_1_s = 'Độ cao của cabin so với mặt đất tại vị trí dừng lại là $%s\\text{ m}$' % (do_cao_cabin - 3)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

        loigiai_nb_1 = (
            '''Vì $BHDE$ là hình chữ nhật nên $HD = BE = %s\\text{ m}$ và $BH = DE = %s\\text{ m}$. \\\\ Độ chênh lệch chiều cao giữa hai đỉnh trụ là $AH = AD - HD = %s - %s = %s\\text{ m}$.'''
            % (h_thap, ngang, h_cao, h_thap, chenh_cao)
        )
        loigiai_th_1 = (
            '''Áp dụng định lí Pythagore vào $\\triangle AHB$ vuông tại $H$, ta có: \\\\ $AB = \\sqrt{AH^2 + BH^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ m}$.'''
            % (chenh_cao, ngang, tong_cap)
        )
        loigiai_vd_1 = (
            '''Hai tam giác vuông $\\triangle AKM$ (vuông tại $K$) và $\\triangle AHB$ (vuông tại $H$) có góc nhọn $\\widehat{A}$ chung nên $\\triangle AKM \\backsim \\triangle AHB$ theo tỉ số $k = \\frac{AM}{AB} = \\frac{%s}{%s} = \\frac{2}{5}$. \\\\ Suy ra khoảng cách ngang $MK = BH \\cdot \\frac{2}{5} = %s \\cdot \\frac{2}{5} = %s\\text{ m}$.'''
            % (da_truot, tong_cap, ngang, kc_ngang_cabin)
        )
        loigiai_vdc_1 = (
            '''Vì $\\triangle AKM \\backsim \\triangle AHB$ theo tỉ số $k = \\frac{2}{5}$ nên $AK = AH \\cdot \\frac{2}{5} = %s \\cdot \\frac{2}{5} = %s\\text{ m}$. \\\\ Độ cao của cabin so với mặt đất tại vị trí $M$ là $KD = AD - AK = %s - %s = %s\\text{ m}$.'''
            % (chenh_cao, ha_thap, h_cao, ha_thap, do_cao_cabin)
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
