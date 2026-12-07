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

def bt_dang15_p2_b4_c4_hh7(self):
    # Dạng 15: Tam giác vuông ABC và tam giác vuông AED trên hai tia đối của AB, AC
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ba = random.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13)])
        ab, ac, bc = bo_ba

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,1.6);\n'
            '\\coordinate (C) at (2.4,0);\n'
            '\\coordinate (D) at (0,-2.4);\n'
            '\\coordinate (E) at (-1.6,0);\n'
            '\\draw[line width=1pt] (B)--(D) (E)--(C) (B)--(C) (E)--(D);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (A) circle (1pt) node[above right] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[left] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho $\\triangle ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Trên tia đối của tia $AB$ lấy điểm $D$ sao cho $AD = AC$. Trên tia đối của tia $AC$ lấy điểm $E$ sao cho $AE = AB$. %s Xét tính đúng sai của các khẳng định sau:'
            % (ab, ac, bc, hinh_ve)
        )

        nb_da_1_d = '\\True $\\triangle ABC = \\triangle AED$ theo trường hợp hai cạnh góc vuông'
        nb_da_1_s = '$\\triangle ABC = \\triangle ADE$ theo trường hợp hai cạnh góc vuông'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Xét $\\triangle ABC$ vuông tại $A$ và $\\triangle AED$ vuông tại $A$ có $AB = AE = %s\\text{ cm}$ và $AC = AD = %s\\text{ cm}$. Vậy $\\triangle ABC = \\triangle AED$ (hai cạnh góc vuông).' % (ab, ac)

        th_da_1_d = '\\True Độ dài cạnh $ED$ bằng $%s\\text{ cm}$' % bc
        th_da_1_s = 'Độ dài cạnh $ED$ bằng $%s\\text{ cm}$' % (ab + ac)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $\\triangle ABC = \\triangle AED$ nên hai cạnh huyền tương ứng bằng nhau, suy ra $ED = BC = %s\\text{ cm}$.' % bc

        vd_da_1_d = '\\True $\\widehat{ABC} = \\widehat{AED}$'
        vd_da_1_s = '$\\widehat{ABC} = \\widehat{ADE}$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $\\triangle ABC = \\triangle AED$ nên hai góc tương ứng bằng nhau là $\\widehat{ABC} = \\widehat{AED}$ và $\\widehat{ACB} = \\widehat{ADE}$.'

        vdc_da_1_d = '\\True Đường thẳng $BC$ vuông góc với đường thẳng $ED$'
        vdc_da_1_s = 'Đường thẳng $BC$ song song với đường thẳng $ED$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Gọi $M$ là giao điểm của $CB$ và $ED$. Trong $\\triangle ABC$ vuông tại $A$ có $\\widehat{ABC} + \\widehat{ACB} = 90^\\circ$. Mà $\\widehat{ABC} = \\widehat{AED}$ và $\\widehat{ACB} = \\widehat{MCE}$ (đối đỉnh) nên $\\widehat{AED} + \\widehat{MCE} = 90^\\circ$. Trong $\\triangle MCE$ suy ra $\\widehat{EMC} = 90^\\circ$, hay $BC \\perp ED$.'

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
