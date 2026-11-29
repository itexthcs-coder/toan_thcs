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
def bt_dang17_p2_b4_c9_hh8(self):
    # Dạng 17: Ứng dụng thiết kế cầu thang và dầm đỡ chịu lực
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([1, 2])
        AC = 3 * k
        AB = 4 * k
        BC = 5 * k
        AN = 1.2 * k
        NC = AC - AN
        MN = AB * NC / AC
        NH = AB * NC / BC
        AN_str = fmt_num(AN)
        NC_str = fmt_num(NC)
        MN_str = fmt_num(MN)
        NH_str = fmt_num(NH)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,4);\n'
            '\\coordinate (C) at (3,0);\n'
            '\\coordinate (N) at (1.2,0);\n'
            '\\coordinate (M) at (1.2,2.4);\n'
            '\\coordinate (H) at (1.848,1.536);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N) (N)--(H);\n'
            '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
            '\\draw[line width=1pt] (1.2,0.22)--(1.42,0.22)--(1.42,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (N) circle (1pt) node[below] {$N$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\fill (H) circle (1pt) node[above right] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một chiếc cầu thang thẳng tựa vào bức tường thẳng đứng tạo thành $\\triangle ABC$ vuông tại $A$ ($A$ là chân tường, $B$ là đỉnh cầu thang trên tường, $C$ là chân cầu thang trên mặt đất). Biết chân cầu thang cách tường $AC = %s\\text{ m}$ và đỉnh cầu thang cao $AB = %s\\text{ m}$. Để tăng độ chắc chắn, người thợ lắp thêm một thanh chống thẳng đứng $MN$ ($M \\in BC$, $N \\in AC$) và một thanh giằng $NH$ vuông góc với thân cầu thang $BC$ ($H \\in BC$).\\n%s'''
            % (AC, AB, hinh_ve)
        )

        nb_da_1_d = '\\True Chiều dài thân cầu thang $BC$ là $%s\\text{ m}$' % BC
        nb_da_1_s = 'Chiều dài thân cầu thang $BC$ là $%s\\text{ m}$' % (BC + 1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        th_da_1_d = '\\True Tam giác vuông $\\triangle HNC$ đồng dạng với $\\triangle ABC$'
        th_da_1_s = 'Tam giác vuông $\\triangle HNC$ đồng dạng với $\\triangle BAC$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        vd_da_1_d = '\\True Nếu thanh chống $MN$ đặt cách chân tường $AN = %s\\text{ m}$ thì chiều cao thanh chống $MN$ là $%s\\text{ m}$' % (AN_str, MN_str)
        vd_da_1_s = 'Nếu thanh chống $MN$ đặt cách chân tường $AN = %s\\text{ m}$ thì chiều cao thanh chống $MN$ là $%s\\text{ m}$' % (AN_str, fmt_num(MN + 0.6))
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        vdc_da_1_d = '\\True Với $AN = %s\\text{ m}$ thì độ dài thanh giằng $NH$ bằng $%s\\text{ m}$' % (AN_str, NH_str)
        vdc_da_1_s = 'Với $AN = %s\\text{ m}$ thì độ dài thanh giằng $NH$ bằng $%s\\text{ m}$' % (AN_str, fmt_num(NH + 0.5))
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

        loigiai_nb_1 = (
            '''Áp dụng định lí Pythagore vào $\\triangle ABC$ vuông tại $A$, ta có: \\ $BC = \\sqrt{AB^2 + AC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ m}$.'''
            % (AB, AC, BC)
        )
        loigiai_th_1 = (
            '''Xét hai tam giác vuông $\\triangle HNC$ (vuông tại $H$) và $\\triangle ABC$ (vuông tại $A$) có góc nhọn $\\widehat{C}$ chung. \\ Suy ra $\\triangle HNC \\backsim \\triangle ABC$ (một cặp góc nhọn bằng nhau).'''
        )
        loigiai_vd_1 = (
            '''Ta có $NC = AC - AN = %s - %s = %s\\text{ m}$. \\ Hai tam giác vuông $\\triangle MNC$ (vuông tại $N$) và $\\triangle BAC$ (vuông tại $A$) có góc $\\widehat{C}$ chung nên $\\triangle MNC \\backsim \\triangle BAC$. \\ Suy ra $\\frac{MN}{AB} = \\frac{NC}{AC} \\Rightarrow MN = \\frac{%s \\cdot %s}{%s} = %s\\text{ m}$.'''
            % (AC, AN_str, NC_str, AB, NC_str, AC, MN_str)
        )
        loigiai_vdc_1 = (
            '''Vì $\\triangle HNC \\backsim \\triangle ABC$ nên $\\frac{NH}{AB} = \\frac{NC}{BC}$. \\ Suy ra $NH = \\frac{AB \\cdot NC}{BC} = \\frac{%s \\cdot %s}{%s} = %s\\text{ m}$.'''
            % (AB, NC_str, BC, NH_str)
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
