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

def bt_dang11_p2_b4_c3_hh7(self):
    # Dạng 11: Biến thể đường gấp khúc tạo góc tù giữa hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gA_tu = random.choice([120, 125, 130, 135, 140])
        gB_tu = random.choice([125, 130, 135, 140, 145])
        g1 = 180 - gA_tu
        g2 = 180 - gB_tu
        gC = g1 + g2
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A1) at (-1.5,2.2);\n'
            '\\coordinate (A2) at (3.5,2.2);\n'
            '\\coordinate (B1) at (-1.5,0);\n'
            '\\coordinate (B2) at (3.5,0);\n'
            '\\coordinate (A) at (1.5,2.2);\n'
            '\\coordinate (B) at (1.7,0);\n'
            '\\coordinate (C) at (0.3,1.1);\n'
            '\\coordinate (T) at (3.2,1.1);\n'
            '\\draw[line width=1pt] (A1)--(A2) (B1)--(B2) (A)--(C)--(B);\n'
            '\\draw[line width=1pt, dashed] (C)--(T);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[left] {$C$};\n'
            '\\node[right] at (A2) {$a$};\n'
            '\\node[right] at (B2) {$b$};\n'
            '\\node[right] at (T) {$t$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hai đường thẳng song song $a$ và $b$. Lấy điểm $A \\in a$, điểm $B \\in b$ và một điểm $C$ nằm trong miền giữa hai đường thẳng $a, b$ '
            'sao cho $\\widehat{CAa} = %s^\\circ$ và $\\widehat{CBb} = %s^\\circ$ (hai tia $Aa, Bb$ cùng hướng về bên phải của đoạn thẳng $AB$, như hình vẽ).\\\\\n'
            '%s' % (gA_tu, gB_tu, hinh_ve)
        )

        # Ý a
        nb_da_1_d = '\\True Kẻ tia $Ct$ đi qua $C$, song song với $a$ và hướng về bên phải. Khi đó $\\widehat{tCA} = %s^\\circ$' % (g1)
        nb_da_1_s = 'Kẻ tia $Ct$ đi qua $C$, song song với $a$ và hướng về bên phải. Khi đó $\\widehat{tCA} = %s^\\circ$' % (gA_tu)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            'Vì tia $Ct // Aa$ nên hai góc $\\widehat{tCA}$ và $\\widehat{CAa}$ ở vị trí trong cùng phía, suy ra $\\widehat{tCA} + \\widehat{CAa} = 180^\\circ \\Rightarrow \\widehat{tCA} = 180^\\circ - %s^\\circ = %s^\\circ$.' % (gA_tu, g1)
        )
        list_nb_2 = [loigiai_nb_1]

        # Ý b
        th_da_1_d = '\\True Tia $Ct$ cũng song song với tia $Bb$ và hướng cùng phía với tia $Bb$'
        th_da_1_s = 'Tia $Ct$ không song song với tia $Bb$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            'Vì đường thẳng chứa tia $Ct$ song song với $a$ và $a // b$ nên đường thẳng chứa tia $Ct$ cũng song song với $b$. Mặt khác hai tia $Ct$ và $Bb$ cùng hướng về bên phải.'
        )
        list_th_2 = [loigiai_th_1]

        # Ý c
        vd_da_1_d = '\\True Số đo góc $\\widehat{tCB}$ bằng $%s^\\circ$' % (g2)
        vd_da_1_s = 'Số đo góc $\\widehat{tCB}$ bằng $%s^\\circ$' % (gB_tu)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Vì tia $Ct // Bb$ nên hai góc $\\widehat{tCB}$ và $\\widehat{CBb}$ ở vị trí trong cùng phía, suy ra $\\widehat{tCB} = 180^\\circ - \\widehat{CBb} = 180^\\circ - %s^\\circ = %s^\\circ$.' % (gB_tu, g2)
        )
        list_vd_2 = [loigiai_vd_1]

        # Ý d
        vdc_da_1_d = '\\True Số đo góc $\\widehat{ACB}$ bằng $%s^\\circ$' % (gC)
        vdc_da_1_s = 'Số đo góc $\\widehat{ACB}$ bằng $%s^\\circ$' % (gC + 15)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Vì tia $Ct$ nằm giữa hai tia $CA$ và $CB$ nên $\\widehat{ACB} = \\widehat{tCA} + \\widehat{tCB} = %s^\\circ + %s^\\circ = %s^\\circ$.' % (g1, g2, gC)
        )
        list_vdc_2 = [loigiai_vdc_1]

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

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
