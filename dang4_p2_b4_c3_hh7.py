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

def bt_dang4_p2_b4_c3_hh7(self):
    # Dạng 4: Hai đường thẳng cắt nhau, góc đối đỉnh, kề bù và tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        half_g = random.randint(18, 35)
        g = 2 * half_g
        kb = 180 - g
        zoyp = 180 - half_g
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (X) at (2.8,0);\n'
            '\\coordinate (Xp) at (-2.8,0);\n'
            '\\coordinate (Y) at (2.0,1.8);\n'
            '\\coordinate (Yp) at (-2.0,-1.8);\n'
            '\\coordinate (Z) at (2.6,1.0);\n'
            '\\draw[line width=1pt] (Xp)--(X) (Yp)--(Y) (O)--(Z);\n'
            '\\fill (O) circle (1pt) node[above left] {$O$};\n'
            '\\fill (X) circle (1pt) node[right] {$x$};\n'
            '\\fill (Xp) circle (1pt) node[left] {$x\\prime$};\n'
            '\\fill (Y) circle (1pt) node[above right] {$y$};\n'
            '\\fill (Yp) circle (1pt) node[below left] {$y\\prime$};\n'
            '\\fill (Z) circle (1pt) node[right] {$z$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hai đường thẳng $xx\\prime$ và $yy\\prime$ cắt nhau tại điểm $O$ sao cho $\\widehat{xOy} = %s^\\circ$. Gọi $Oz$ là tia phân giác của $\\widehat{xOy}$ (như hình vẽ).\\*\n'
            '%s' % (g, hinh_ve)
        )

        # Ý a
        nb_da_1_d = '\\True $\\widehat{x\\prime Oy\\prime} = %s^\\circ$ vì là góc đối đỉnh với $\\widehat{xOy}$' % (g)
        nb_da_1_s = '$\\widehat{x\\prime Oy\\prime} = %s^\\circ$ vì kề bù với $\\widehat{xOy}$' % (kb)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            'Hai đường thẳng $xx\\prime$ và $yy\\prime$ cắt nhau tại $O$ nên $\\widehat{x\\prime Oy\\prime}$ và $\\widehat{xOy}$ là hai góc đối đỉnh. '
            'Theo định lí hai góc đối đỉnh thì bằng nhau, ta có $\\widehat{x\\prime Oy\\prime} = \\widehat{xOy} = %s^\\circ$.' % (g)
        )
        list_nb_2 = [loigiai_nb_1]

        # Ý b
        th_da_1_d = '\\True $\\widehat{xOy\\prime} = %s^\\circ$ vì kề bù với $\\widehat{xOy}$' % (kb)
        th_da_1_s = '$\\widehat{xOy\\prime} = %s^\\circ$' % (kb - 10)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            'Vì $Oy$ và $Oy\\prime$ là hai tia đối nhau nên $\\widehat{xOy}$ và $\\widehat{xOy\\prime}$ là hai góc kề bù. '
            'Suy ra $\\widehat{xOy\\prime} = 180^\\circ - \\widehat{xOy} = 180^\\circ - %s^\\circ = %s^\\circ$.' % (g, kb)
        )
        list_th_2 = [loigiai_th_1]

        # Ý c
        vd_da_1_d = '\\True Hai góc $\\widehat{xOy\\prime}$ và $\\widehat{x\\prime Oy}$ bằng nhau và là hai góc đối đỉnh'
        vd_da_1_s = 'Hai góc $\\widehat{xOy\\prime}$ và $\\widehat{x\\prime Oy}$ bằng nhau nhưng không phải là hai góc đối đỉnh'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Vì $Ox$ là tia đối của tia $Ox\\prime$ và $Oy\\prime$ là tia đối của tia $Oy$ nên $\\widehat{xOy\\prime}$ và $\\widehat{x\\prime Oy}$ là hai góc đối đỉnh, do đó chúng bằng nhau và cùng bằng $%s^\\circ$.' % (kb)
        )
        list_vd_2 = [loigiai_vd_1]

        # Ý d
        vdc_da_1_d = '\\True Số đo góc $\\widehat{zOy\\prime}$ bằng $%s^\\circ$' % (zoyp)
        vdc_da_1_s = 'Số đo góc $\\widehat{zOy\\prime}$ bằng $%s^\\circ$' % (kb + half_g)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Vì $Oz$ là tia phân giác của $\\widehat{xOy}$ nên $\\widehat{zOy} = \\dfrac{\\widehat{xOy}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\* '
            'Mặt khác $\\widehat{zOy}$ và $\\widehat{zOy\\prime}$ là hai góc kề bù nên $\\widehat{zOy\\prime} = 180^\\circ - \\widehat{zOy} = 180^\\circ - %s^\\circ = %s^\\circ$.' % (g, half_g, half_g, zoyp)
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
