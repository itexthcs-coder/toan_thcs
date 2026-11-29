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
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang15_p2_b2_c9_hh8(self):
    # Dạng 15: Hai cặp điểm trên hai cạnh của một góc và giao điểm dây chéo
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = [
            (3, 8, 4, 6),
            (2, 6, 3, 4),
            (4, 10, 5, 8),
            (3, 12, 4, 9),
            (6, 15, 10, 9)
        ]
        oa, ob, oc, od = random.choice(bo_so)
        ab = ob - oa
        cd = od - oc
        frac_k = Fraction(oa, oc)
        str_k = '\\dfrac{%s}{%s}' % (frac_k.numerator, frac_k.denominator)
        frac_i = Fraction(ab, cd)
        str_i = str(frac_i.numerator) if frac_i.denominator == 1 else '\\dfrac{%s}{%s}' % (frac_i.numerator, frac_i.denominator)
        frac_i_sai = Fraction(cd, ab)
        str_i_sai = str(frac_i_sai.numerator) if frac_i_sai.denominator == 1 else '\\dfrac{%s}{%s}' % (frac_i_sai.numerator, frac_i_sai.denominator)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (X) at (5.2,2.4);\n'
            '\\coordinate (Y) at (5.2,-1.6);\n'
            '\\coordinate (A) at ($(O)!0.38!(X)$);\n'
            '\\coordinate (B) at ($(O)!0.85!(X)$);\n'
            '\\coordinate (C) at ($(O)!0.48!(Y)$);\n'
            '\\coordinate (D) at ($(O)!0.75!(Y)$);\n'
            '\\coordinate (I) at (intersection of A--D and B--C);\n'
            '\\draw[line width=1pt] (X)--(O)--(Y) (A)--(D) (B)--(C);\n'
            '\\fill (O) circle (1pt) node[left] {$O$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below left] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (I) circle (1pt) node[right] {$I$};\n'
            '\\node[above right] at (X) {$x$};\n'
            '\\node[below right] at (Y) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho góc $xOy$. Trên tia $Ox$ lấy hai điểm $A, B$ sao cho $OA = %s\\text{ cm}$, $OB = %s\\text{ cm}$. Trên tia $Oy$ lấy hai điểm $C, D$ sao cho $OC = %s\\text{ cm}$, $OD = %s\\text{ cm}$. Gọi $I$ là giao điểm của $AD$ và $BC$.\\
%s''' % (oa, ob, oc, od, hinh_ve)
        )

        # Mệnh đề a (Nhận biết)
        nb_da_1_d = '\\True $\\triangle OAD \\backsim \\triangle OCB$ theo trường hợp cạnh – góc – cạnh'
        nb_da_1_s = '$\\triangle OAD \\backsim \\triangle OBC$ theo trường hợp cạnh – góc – cạnh'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        nb_da_1 = random.choice(list_nb_da_1)
        list_nb_1 = [nb_da_1]
        loigiai_nb_1 = (
            '''Xét $\\triangle OAD$ và $\\triangle OCB$ có góc $O$ chung và $\\dfrac{OA}{OC} = \\dfrac{%s}{%s} = %s$, $\\dfrac{OD}{OB} = \\dfrac{%s}{%s} = %s$.\\
Suy ra $\\triangle OAD \\backsim \\triangle OCB$ (c.g.c).''' % (oa, oc, str_k, od, ob, str_k)
        )
        list_nb_2 = [loigiai_nb_1]

        # Mệnh đề b (Thông hiểu)
        th_da_1_d = '\\True Tỉ số độ dài hai đoạn thẳng $\\dfrac{AD}{BC}$ bằng $%s$' % str_k
        th_da_1_s = 'Tỉ số độ dài hai đoạn thẳng $\\dfrac{AD}{BC}$ bằng $\\dfrac{%s}{%s}$' % (oa, ob)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        th_da_1 = random.choice(list_th_da_1)
        list_th_1 = [th_da_1]
        loigiai_th_1 = (
            '''Vì $\\triangle OAD \\backsim \\triangle OCB$ nên $\\dfrac{AD}{CB} = \\dfrac{OA}{OC} = %s$.''' % str_k
        )
        list_th_2 = [loigiai_th_1]

        # Mệnh đề c (Vận dụng)
        vd_da_1_d = '\\True $\\triangle IAB \\backsim \\triangle ICD$ theo trường hợp góc – góc'
        vd_da_1_s = '$\\triangle IAB \\backsim \\triangle IDC$ theo trường hợp góc – góc'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        vd_da_1 = random.choice(list_vd_da_1)
        list_vd_1 = [vd_da_1]
        loigiai_vd_1 = (
            '''Từ $\\triangle OAD \\backsim \\triangle OCB$ suy ra $\\widehat{OAD} = \\widehat{OCB}$, hai góc kề bù với chúng cũng bằng nhau nên $\\widehat{IAB} = \\widehat{ICD}$.\\
Xét $\\triangle IAB$ và $\\triangle ICD$ có $\\widehat{IAB} = \\widehat{ICD}$ và $\\widehat{AIB} = \\widehat{CID}$ (đối đỉnh) nên $\\triangle IAB \\backsim \\triangle ICD$ (g.g).'''
        )
        list_vd_2 = [loigiai_vd_1]

        # Mệnh đề d (Vận dụng cao)
        vdc_da_1_d = '\\True Tỉ số $\\dfrac{IA}{IC}$ bằng $%s$' % str_i
        vdc_da_1_s = 'Tỉ số $\\dfrac{IA}{IC}$ bằng $%s$' % str_i_sai
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        vdc_da_1 = random.choice(list_vdc_da_1)
        list_vdc_1 = [vdc_da_1]
        loigiai_vdc_1 = (
            '''Ta có $AB = OB - OA = %s - %s = %s\\text{ (cm)}$ và $CD = OD - OC = %s - %s = %s\\text{ (cm)}$.\\
Vì $\\triangle IAB \\backsim \\triangle ICD$ nên $\\dfrac{IA}{IC} = \\dfrac{AB}{CD} = \\dfrac{%s}{%s} = %s$.'''
            % (ob, oa, ab, od, oc, cd, ab, cd, str_i)
        )
        list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    # Lặp đến khi đáp án có từ 1 đến 3 đúng
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)
        
        if 1 <= true_count <= 3:
            break

    # Gán lại vào list
    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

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

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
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
