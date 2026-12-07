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

from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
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
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang17_p2_b4_c4_hh7(self):
    # Dạng 17 (Thực tế): Đo chiều rộng khúc sông gián tiếp
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bd = random.choice([24, 28, 32, 35, 40, 45])
        ab = random.choice([16, 20, 22, 26])
        am = ab // 2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (4.4,0);\n'
            '\\coordinate (M) at (2.2,0);\n'
            '\\coordinate (C) at (0,2.2);\n'
            '\\coordinate (D) at (4.4,-2.2);\n'
            '\\draw[line width=1pt] (A)--(B) (A)--(C) (B)--(D) (C)--(D);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0) (4.4,-0.25)--(4.15,-0.25)--(4.15,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (M) circle (1pt) node[above left] {$M$};\n'
            '\\fill (C) circle (1pt) node[above left] {$C$};\n'
            '\\fill (D) circle (1pt) node[below right] {$D$};\n'
            '\\node[right] at (4.4,-2.2) {$x$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Để đo chiều rộng $AC$ của một khúc sông mà không cần sang bờ bên kia, một kĩ sư chọn hai điểm $A, B$ trên bờ này cách nhau $AB = %s\\text{ m}$ sao cho $AB \\perp AC$ (với $C$ là một gốc cây sát mép bờ bên kia). Từ $B$, kĩ sư kẻ tia $Bx \\perp AB$ (về phía ngược lại với $C$). Gọi $M$ là trung điểm của $AB$. Kĩ sư đi trên tia $Bx$ đến điểm $D$ sao cho ba điểm $C, M, D$ thẳng hàng và đo được $BD = %s\\text{ m}$. %s Xét tính đúng sai của các khẳng định sau:'
            % (ab, bd, hinh_ve)
        )

        nb_da_1_d = '\\True $\\triangle MAC$ vuông tại $A$ và $\\triangle MBD$ vuông tại $B$'
        nb_da_1_s = '$\\triangle MAC$ và $\\triangle MBD$ là hai tam giác vuông tại $M$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Vì $AB \\perp AC$ nên $\\widehat{MAC} = 90^\\circ$; vì $Bx \\perp AB$ nên $\\widehat{MBD} = 90^\\circ$. Vậy $\\triangle MAC$ vuông tại $A$ và $\\triangle MBD$ vuông tại $B$.'

        th_da_1_d = '\\True $\\triangle MAC = \\triangle MBD$ theo trường hợp cạnh góc vuông – góc nhọn kề'
        th_da_1_s = '$\\triangle MAC = \\triangle MBD$ theo trường hợp cạnh huyền – góc nhọn'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $M$ là trung điểm của $AB = %s\\text{ m}$ nên $MA = MB = %s\\text{ m}$. Xét $\\triangle MAC$ vuông tại $A$ và $\\triangle MBD$ vuông tại $B$ có $MA = MB$ và $\\widehat{AMC} = \\widehat{BMD}$ (hai góc đối đỉnh). Vậy $\\triangle MAC = \\triangle MBD$ (cạnh góc vuông – góc nhọn kề).' % (ab, am)

        vd_da_1_d = '\\True Chiều rộng khúc sông $AC$ đúng bằng độ dài đoạn thẳng $BD$ đo được trên bờ'
        vd_da_1_s = 'Chiều rộng khúc sông $AC$ bằng một nửa độ dài đoạn thẳng $BD$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $\\triangle MAC = \\triangle MBD$ nên hai cạnh tương ứng bằng nhau, suy ra $AC = BD$.'

        vdc_da_1_d = '\\True Chiều rộng của khúc sông đó là $%s\\text{ m}$' % bd
        vdc_da_1_s = 'Chiều rộng của khúc sông đó là $%s\\text{ m}$' % ab
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Vì $AC = BD$ mà đo được $BD = %s\\text{ m}$ nên chiều rộng khúc sông là $AC = %s\\text{ m}$.' % (bd, bd)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= sum('\\True' in ans for ans in answers) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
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
