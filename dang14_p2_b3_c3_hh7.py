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

def bt_dang14_p2_b3_c3_hh7(self):
    # Dạng 14: Tính góc khi có hai cặp đường thẳng song song cắt nhau
    gA = random.choice([65, 70, 72, 75, 80])
    gD = 180 - gA

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A1) at (0,2.4);\n'
        '\\coordinate (A2) at (6.2,2.4);\n'
        '\\coordinate (B1) at (0,0);\n'
        '\\coordinate (B2) at (6.2,0);\n'
        '\\coordinate (C1) at (0.8,-0.6);\n'
        '\\coordinate (C2) at (2.4,3);\n'
        '\\coordinate (D1) at (3.8,-0.6);\n'
        '\\coordinate (D2) at (5.4,3);\n'
        '\\coordinate (A) at (intersection of A1--A2 and C1--C2);\n'
        '\\coordinate (B) at (intersection of A1--A2 and D1--D2);\n'
        '\\coordinate (C) at (intersection of B1--B2 and D1--D2);\n'
        '\\coordinate (D) at (intersection of B1--B2 and C1--C2);\n'
        '\\draw[line width=1pt] (A1)--(A2) node[right] {$a$};\n'
        '\\draw[line width=1pt] (B1)--(B2) node[right] {$b$};\n'
        '\\draw[line width=1pt] (C1)--(C2) node[above] {$c$};\n'
        '\\draw[line width=1pt] (D1)--(D2) node[above] {$d$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\node at (2.45,2.1) {$%s^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % gA

    noidungcauhoi = (
        'Cho hai đường thẳng song song $a$ và $b$ cắt hai đường thẳng song song $c$ và $d$ lần lượt tại bốn điểm $A, B, C, D$ (như hình vẽ). Biết góc nhọn tại đỉnh $A$ là $\\widehat{DAB} = %s^\\circ$. Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (gA, tikz)
    )

    list_nb_da_1 = [
        '\\True Số đo góc $\\widehat{ADC}$ bằng $%s^\\circ$' % gD,
        'Số đo góc $\\widehat{ADC}$ bằng $%s^\\circ$' % gA
    ]
    loigiai_nb_1 = (
        'Vì $a // b$ nên hai góc trong cùng phía $\\widehat{DAB}$ và $\\widehat{ADC}$ bù nhau, suy ra $\\widehat{ADC} = 180^\\circ - %s^\\circ = %s^\\circ$.'
        % (gA, gD)
    )

    list_th_da_1 = [
        '\\True Số đo góc $\\widehat{ABC}$ bằng $%s^\\circ$' % gD,
        'Số đo góc $\\widehat{ABC}$ bằng $%s^\\circ$' % gA
    ]
    loigiai_th_1 = (
        'Vì $c // d$ nên hai góc trong cùng phía $\\widehat{DAB}$ và $\\widehat{ABC}$ bù nhau, suy ra $\\widehat{ABC} = 180^\\circ - %s^\\circ = %s^\\circ$.'
        % (gA, gD)
    )

    list_vd_da_1 = [
        '\\True Hai góc đối diện $\\widehat{DAB}$ và $\\widehat{BCD}$ có số đo bằng nhau và cùng bằng $%s^\\circ$' % gA,
        'Hai góc đối diện $\\widehat{DAB}$ và $\\widehat{BCD}$ có số đo khác nhau'
    ]
    loigiai_vd_1 = (
        'Vì $a // b$ nên $\\widehat{ABC} + \\widehat{BCD} = 180^\\circ$ (hai góc trong cùng phía). Suy ra $\\widehat{BCD} = 180^\\circ - %s^\\circ = %s^\\circ = \\widehat{DAB}$.'
        % (gD, gA)
    )

    list_vdc_da_1 = [
        '\\True Tổng số đo bốn góc trong $\\widehat{DAB} + \\widehat{ABC} + \\widehat{BCD} + \\widehat{CDA}$ bằng $360^\\circ$',
        'Tổng số đo bốn góc trong $\\widehat{DAB} + \\widehat{ABC} + \\widehat{BCD} + \\widehat{CDA}$ bằng $300^\\circ$'
    ]
    loigiai_vdc_1 = (
        'Ta có $\\widehat{DAB} + \\widehat{ABC} + \\widehat{BCD} + \\widehat{CDA} = %s^\\circ + %s^\\circ + %s^\\circ + %s^\\circ = 360^\\circ$.'
        % (gA, gD, gA, gD)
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
