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

def bt_dang5_p2_b3_c3_hh7(self):
    # Dạng 5: Tỉ số góc và hiệu hai góc tạo bởi một đường thẳng cắt hai đường thẳng song song
    diff = random.choice([20, 30, 40, 50, 60])
    g_tu = (180 + diff) // 2
    g_nhon = (180 - diff) // 2
    ts = Fraction(g_nhon, g_tu)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A1) at (0,2.2);\n'
        '\\coordinate (A2) at (6,2.2);\n'
        '\\coordinate (C1) at (0,0);\n'
        '\\coordinate (C2) at (6,0);\n'
        '\\coordinate (E1) at (1.8,-0.6);\n'
        '\\coordinate (E2) at (4.2,2.8);\n'
        '\\coordinate (M) at (intersection of A1--A2 and E1--E2);\n'
        '\\coordinate (N) at (intersection of C1--C2 and E1--E2);\n'
        '\\draw[line width=1pt] (A1) node[left] {$a$} -- (A2) node[right] {$b$};\n'
        '\\draw[line width=1pt] (C1) node[left] {$c$} -- (C2) node[right] {$d$};\n'
        '\\draw[line width=1pt] (E1) node[below left] {$e$} -- (E2) node[above right] {$f$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (N) circle (1pt) node[below right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hai đường thẳng song song $ab$ và $cd$. Đường thẳng $ef$ cắt $ab$ tại $M$ và cắt $cd$ tại $N$ tạo thành hai góc trong cùng phía $\\widehat{bMN}$ và $\\widehat{dNM}$ thỏa mãn $\\widehat{bMN} - \\widehat{dNM} = %s^\\circ$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau:\\*\n%s'
        % (diff, tikz)
    )

    list_nb_da_1 = [
        '\\True $\\widehat{bMN} + \\widehat{dNM} = 180^\\circ$',
        '$\\widehat{bMN} = \\widehat{dNM}$'
    ]
    loigiai_nb_1 = (
        'Vì $ab // cd$ nên hai góc trong cùng phía $\\widehat{bMN}$ và $\\widehat{dNM}$ bù nhau, tức là $\\widehat{bMN} + \\widehat{dNM} = 180^\\circ$.'
    )

    list_th_da_1 = [
        '\\True Số đo góc $\\widehat{bMN}$ bằng $%s^\\circ$' % g_tu,
        'Số đo góc $\\widehat{bMN}$ bằng $%s^\\circ$' % g_nhon
    ]
    loigiai_th_1 = (
        'Từ $\\widehat{bMN} + \\widehat{dNM} = 180^\\circ$ và $\\widehat{bMN} - \\widehat{dNM} = %s^\\circ$, suy ra $\\widehat{bMN} = \\dfrac{180^\\circ + %s^\\circ}{2} = %s^\\circ$.'
        % (diff, diff, g_tu)
    )

    list_vd_da_1 = [
        '\\True Số đo góc $\\widehat{aMN}$ bằng $%s^\\circ$' % g_nhon,
        'Số đo góc $\\widehat{aMN}$ bằng $%s^\\circ$' % g_tu
    ]
    loigiai_vd_1 = (
        'Ta có $\\widehat{dNM} = 180^\\circ - %s^\\circ = %s^\\circ$. Vì $ab // cd$ nên $\\widehat{aMN}$ và $\\widehat{dNM}$ là hai góc so le trong, suy ra $\\widehat{aMN} = \\widehat{dNM} = %s^\\circ$.'
        % (g_tu, g_nhon, g_nhon)
    )

    list_vdc_da_1 = [
        '\\True Tỉ số giữa số đo góc $\\widehat{dNM}$ và góc $\\widehat{bMN}$ là $\\dfrac{%s}{%s}$' % (ts.numerator, ts.denominator),
        'Tỉ số giữa số đo góc $\\widehat{dNM}$ và góc $\\widehat{bMN}$ là $\\dfrac{%s}{%s}$' % (ts.denominator, ts.numerator)
    ]
    loigiai_vdc_1 = (
        'Tỉ số giữa số đo góc $\\widehat{dNM}$ và góc $\\widehat{bMN}$ là $\\dfrac{%s^\\circ}{%s^\\circ} = \\dfrac{%s}{%s}$.'
        % (g_nhon, g_tu, ts.numerator, ts.denominator)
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
