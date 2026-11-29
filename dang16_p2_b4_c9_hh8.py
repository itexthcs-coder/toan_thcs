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
def bt_dang16_p2_b4_c9_hh8(self):
    # Dạng 16: Ứng dụng gương phẳng đo chiều cao tòa nhà (Phản xạ ánh sáng)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([12, 15, 16, 20])
        CM = 1.5
        BM = CM * k
        CD = 1.6
        AB = CD * k
        so_tang = 8
        chieu_cao_tang = AB / so_tang
        BM_str = fmt_num(BM)
        CM_str = fmt_num(CM)
        CD_str = fmt_num(CD)
        AB_str = fmt_num(AB)
        tang_str = fmt_num(chieu_cao_tang)
        tang_sai_str = fmt_num(chieu_cao_tang + 0.3)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (A) at (0,3.2);\n'
            '\\coordinate (M) at (4,0);\n'
            '\\coordinate (C) at (5.5,0);\n'
            '\\coordinate (D) at (5.5,1.2);\n'
            '\\draw[line width=1pt] (B)--(A) (B)--(C) (C)--(D);\n'
            '\\draw[line width=1pt, dashed] (A)--(M) (M)--(D);\n'
            '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
            '\\draw[line width=1pt] (5.28,0)--(5.28,0.22)--(5.5,0.22);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Để đo chiều cao $AB$ của một tòa chung cư, bạn Minh đặt một chiếc gương phẳng nằm ngửa trên mặt đất tại điểm $M$ cách chân tòa nhà $BM = %s\\text{ m}$. Minh lùi ra xa gương theo phương thẳng hàng với chân tòa nhà đến điểm $C$ cách gương $CM = %s\\text{ m}$ thì nhìn thấy đỉnh $A$ của tòa nhà qua gương. Biết khoảng cách từ mặt đất đến mắt bạn Minh là $CD = %s\\text{ m}$ và theo định luật phản xạ ánh sáng thì góc tới bằng góc phản xạ ($\\widehat{AMB} = \\widehat{DMC}$).\\n%s'''
            % (BM_str, CM_str, CD_str, hinh_ve)
        )

        nb_da_1_d = '\\True Hai tam giác vuông $\\triangle ABM$ và $\\triangle DCM$ đồng dạng theo trường hợp góc nhọn'
        nb_da_1_s = 'Hai tam giác vuông $\\triangle ABM$ và $\\triangle DMC$ đồng dạng theo trường hợp góc nhọn'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        th_da_1_d = '\\True Tỉ số đồng dạng của $\\triangle ABM$ và $\\triangle DCM$ là $%s$' % k
        th_da_1_s = 'Tỉ số đồng dạng của $\\triangle ABM$ và $\\triangle DCM$ là $%s$' % (k + 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        vd_da_1_d = '\\True Chiều cao $AB$ của tòa chung cư là $%s\\text{ m}$' % AB_str
        vd_da_1_s = 'Chiều cao $AB$ của tòa chung cư là $%s\\text{ m}$' % fmt_num(AB + 2.4)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        vdc_da_1_d = '\\True Nếu tòa nhà có $%s$ tầng với chiều cao mỗi tầng như nhau thì mỗi tầng cao $%s\\text{ m}$' % (so_tang, tang_str)
        vdc_da_1_s = 'Nếu tòa nhà có $%s$ tầng với chiều cao mỗi tầng như nhau thì mỗi tầng cao $%s\\text{ m}$' % (so_tang, tang_sai_str)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

        loigiai_nb_1 = (
            '''Xét hai tam giác vuông $\\triangle ABM$ (vuông tại $B$) và $\\triangle DCM$ (vuông tại $C$) có $\\widehat{AMB} = \\widehat{DMC}$ (theo định luật phản xạ ánh sáng). \\ Suy ra $\\triangle ABM \\backsim \\triangle DCM$ (một cặp góc nhọn bằng nhau).'''
        )
        loigiai_th_1 = (
            '''Tỉ số đồng dạng của $\\triangle ABM$ và $\\triangle DCM$ là $k = \\frac{BM}{CM} = \\frac{%s}{%s} = %s$.'''
            % (BM_str, CM_str, k)
        )
        loigiai_vd_1 = (
            '''Vì $\\triangle ABM \\backsim \\triangle DCM$ theo tỉ số $k = %s$ nên $\\frac{AB}{CD} = %s$. \\ Suy ra chiều cao tòa nhà là $AB = CD \\cdot %s = %s \\cdot %s = %s\\text{ m}$.'''
            % (k, k, k, CD_str, k, AB_str)
        )
        loigiai_vdc_1 = (
            '''Chiều cao trung bình mỗi tầng của tòa chung cư là $\\frac{AB}{%s} = \\frac{%s}{%s} = %s\\text{ m}$.'''
            % (so_tang, AB_str, so_tang, tang_str)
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
