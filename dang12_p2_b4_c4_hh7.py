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

def bt_dang12_p2_b4_c4_hh7(self):
    # Dạng 12: Hai đường thẳng xx' và yy' cắt nhau tại O, OA = OB trên tia đối nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        oa = random.choice([5, 6, 7, 8, 10])
        ah = random.choice([3, 4])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (Y1) at (-3.5,0);\n'
            '\\coordinate (Y2) at (3.5,0);\n'
            '\\coordinate (X1) at (-3.2,-2.0);\n'
            '\\coordinate (X2) at (3.2,2.0);\n'
            '\\coordinate (A) at (2.4,1.5);\n'
            '\\coordinate (B) at (-2.4,-1.5);\n'
            '\\coordinate (H) at (2.4,0);\n'
            '\\coordinate (K) at (-2.4,0);\n'
            '\\draw[line width=1pt] (Y1)--(Y2) (X1)--(X2) (A)--(H) (B)--(K);\n'
            '\\draw[line width=1pt] (2.4,0.25)--(2.15,0.25)--(2.15,0) (-2.4,-0.25)--(-2.15,-0.25)--(-2.15,0);\n'
            '\\fill (O) circle (1pt) node[above left] {$O$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (K) circle (1pt) node[above] {$K$};\n'
            '\\node[right] at (X2) {$x$};\n'
            '\\node[left] at (X1) {$x^\\prime$};\n'
            '\\node[right] at (Y2) {$y$};\n'
            '\\node[left] at (Y1) {$y^\\prime$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hai đường thẳng $xx^\\prime$ và $yy^\\prime$ cắt nhau tại $O$. Trên tia $Ox$ lấy điểm $A$, trên tia $Ox^\\prime$ lấy điểm $B$ sao cho $OA = OB = %s\\text{ cm}$. Từ $A$ và $B$ lần lượt kẻ các đường vuông góc xuống $yy^\\prime$ tại $H$ và $K$, biết $AH = %s\\text{ cm}$. %s Xét tính đúng sai của các khẳng định sau:'
            % (oa, ah, hinh_ve)
        )

        nb_da_1_d = '\\True $\\widehat{AOH} = \\widehat{BOK}$ vì là hai góc đối đỉnh'
        nb_da_1_s = '$\\widehat{AOH} + \\widehat{BOK} = 90^\\circ$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Vì hai đường thẳng $xx^\\prime$ và $yy^\\prime$ cắt nhau tại $O$ nên $\\widehat{AOH}$ và $\\widehat{BOK}$ là hai góc đối đỉnh, suy ra $\\widehat{AOH} = \\widehat{BOK}$.'

        th_da_1_d = '\\True $\\triangle OAH = \\triangle OBK$ theo trường hợp cạnh huyền – góc nhọn'
        th_da_1_s = '$\\triangle OAH = \\triangle OBK$ theo trường hợp hai cạnh góc vuông'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Xét $\\triangle OAH$ vuông tại $H$ và $\\triangle OBK$ vuông tại $K$ có cạnh huyền $OA = OB = %s\\text{ cm}$ và $\\widehat{AOH} = \\widehat{BOK}$ (đối đỉnh). Vậy $\\triangle OAH = \\triangle OBK$ (cạnh huyền – góc nhọn).' % oa

        vd_da_1_d = '\\True Độ dài đoạn thẳng $BK$ bằng $%s\\text{ cm}$' % ah
        vd_da_1_s = 'Độ dài đoạn thẳng $BK$ bằng $%s\\text{ cm}$' % oa
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $\\triangle OAH = \\triangle OBK$ nên hai cạnh tương ứng bằng nhau, suy ra $BK = AH = %s\\text{ cm}$.' % ah

        vdc_da_1_d = '\\True $O$ là trung điểm của đoạn thẳng $HK$'
        vdc_da_1_s = '$H$ là trung điểm của đoạn thẳng $OK$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Vì $\\triangle OAH = \\triangle OBK$ nên $OH = OK$. Mặt khác $H$ và $K$ nằm trên hai tia đối nhau $Oy$ và $Oy^\\prime$ nên $O$ nằm giữa $H$ và $K$. Vậy $O$ là trung điểm của đoạn thẳng $HK$.'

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
