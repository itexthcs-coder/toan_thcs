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


def bt_dang18_p2_b2_c9_hh8(self):
    # Dạng 18 (Thực tế): Thiết kế thanh giằng ngang cho thang chữ A
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = Decimal('2.5')
        am = Decimal(str(random.choice(['1.0', '1.5', '2.0'])))
        bc = Decimal(str(random.choice(['1.2', '1.4', '1.6', '1.8'])))
        frac_k = Fraction(int(am * 10), int(ab * 10))
        str_k = '\\dfrac{%s}{%s}' % (frac_k.numerator, frac_k.denominator)
        mn = (bc * frac_k.numerator) / Decimal(str(frac_k.denominator))
        mn_sai = mn + Decimal('0.2')

        mn2 = (bc * Decimal('4')) / Decimal('5')
        mn2_sai = bc - Decimal('0.2')

        str_ab = str(ab).replace('.', ',')
        str_am = str(am).replace('.', ',')
        str_bc = str(bc).replace('.', ',')
        str_mn = str(mn).replace('.', ',')
        str_mn_sai = str(mn_sai).replace('.', ',')
        str_mn2 = str(mn2).replace('.', ',')
        str_mn2_sai = str(mn2_sai).replace('.', ',')

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.5,3.2);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (3.0,0);\n'
            '\\coordinate (M) at ($(A)!0.6!(B)$);\n'
            '\\coordinate (N) at ($(A)!0.6!(C)$);\n'
            '\\draw[line width=1pt] (A)--(B) (A)--(C) (M)--(N);\n'
            '\\draw[line width=1pt, dashed] (B)--(C);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (M) circle (1pt) node[left] {$M$};\n'
            '\\fill (N) circle (1pt) node[right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một chiếc thang chữ A khi mở ra tạo thành tam giác cân $ABC$ tại đỉnh $A$, với chiều dài mỗi chân thang $AB = AC = %s\\text{ m}$ và khoảng cách giữa hai chân thang trên mặt đất là $BC = %s\\text{ m}$. Người thợ gắn một thanh giằng ngang $MN$ song song với mặt đất nối hai chân thang ($M \\in AB, N \\in AC$), sao cho điểm $M$ cách đỉnh $A$ một khoảng $AM = %s\\text{ m}$.\\
%s''' % (str_ab, str_bc, str_am, hinh_ve)
        )

        # Mệnh đề a (Nhận biết)
        nb_da_1_d = '\\True $\\triangle AMN \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k = %s$' % str_k
        nb_da_1_s = '$\\triangle AMN \\backsim \\triangle ACB$ theo tỉ số đồng dạng $k = %s$' % str_k
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        nb_da_1 = random.choice(list_nb_da_1)
        list_nb_1 = [nb_da_1]
        loigiai_nb_1 = (
            '''Vì $MN // BC$ nên $\\triangle AMN \\backsim \\triangle ABC$ (g.g) theo tỉ số đồng dạng $k = \\dfrac{AM}{AB} = \\dfrac{%s}{%s} = %s$.'''
            % (str_am, str_ab, str_k)
        )
        list_nb_2 = [loigiai_nb_1]

        # Mệnh đề b (Thông hiểu)
        th_da_1_d = '\\True Độ dài thanh giằng ngang $MN$ cần cắt là $%s\\text{ m}$' % str_mn
        th_da_1_s = 'Độ dài thanh giằng ngang $MN$ cần cắt là $%s\\text{ m}$' % str_mn_sai
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        th_da_1 = random.choice(list_th_da_1)
        list_th_1 = [th_da_1]
        loigiai_th_1 = (
            '''Vì $\\triangle AMN \\backsim \\triangle ABC$ nên $\\dfrac{MN}{BC} = \\dfrac{AM}{AB} = %s$.\\
Suy ra $MN = %s \\cdot %s = %s\\text{ (m)}$.''' % (str_k, str_bc, str_k, str_mn)
        )
        list_th_2 = [loigiai_th_1]

        # Mệnh đề c (Vận dụng)
        vd_da_1_d = '\\True Điểm $N$ cách đỉnh $A$ một khoảng $AN = %s\\text{ m}$' % str_am
        vd_da_1_s = 'Điểm $N$ cách đỉnh $A$ một khoảng $AN = %s\\text{ m}$' % str_mn
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        vd_da_1 = random.choice(list_vd_da_1)
        list_vd_1 = [vd_da_1]
        loigiai_vd_1 = (
            '''Vì $\\triangle ABC$ cân tại $A$ ($AB = AC$) và $\\dfrac{AN}{AC} = \\dfrac{AM}{AB}$ nên $AN = AM = %s\\text{ m}$.''' % str_am
        )
        list_vd_2 = [loigiai_vd_1]

        # Mệnh đề d (Vận dụng cao)
        vdc_da_1_d = '''\\True Nếu gắn thanh giằng mới $M'N'$ cách chân thang $0,5\\text{ m}$ ($M'B = 0,5\\text{ m}$) thì $M'N' = %s\\text{ m}$''' % str_mn2
        vdc_da_1_s = '''Nếu gắn thanh giằng mới $M'N'$ cách chân thang $0,5\\text{ m}$ ($M'B = 0,5\\text{ m}$) thì $M'N' = %s\\text{ m}$''' % str_mn2_sai
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        vdc_da_1 = random.choice(list_vdc_da_1)
        list_vdc_1 = [vdc_da_1]
        loigiai_vdc_1 = (
            '''Khi $M'B = 0,5\\text{ m}$ thì $AM' = 2,5 - 0,5 = 2\\text{ m}$.\\
Tỉ số đồng dạng mới là $\\dfrac{AM'}{AB} = \\dfrac{2}{2,5} = \\dfrac{4}{5}$, suy ra $M'N' = %s \\cdot \\dfrac{4}{5} = %s\\text{ (m)}$.'''
            % (str_bc, str_mn2)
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
