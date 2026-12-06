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

def bt_dang3_p2_b4_c3_hh7(self):
    # Dạng 3: Điều kiện tia phân giác của một góc và phản ví dụ tia đối
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        half_ang = random.randint(25, 42)
        full_ang = 2 * half_ang
        obtuse_ang = 180 - half_ang
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (M) at (3,0);\n'
            '\\coordinate (N) at (1.2,2.6);\n'
            '\\coordinate (T) at (2.4,1.6);\n'
            '\\coordinate (Tp) at (-2.4,-1.6);\n'
            '\\draw[line width=1pt] (O)--(M) (O)--(N) (O)--(T);\n'
            '\\draw[line width=1pt, dashed] (O)--(Tp);\n'
            '\\fill (O) circle (1pt) node[above left] {$O$};\n'
            '\\fill (M) circle (1pt) node[right] {$m$};\n'
            '\\fill (N) circle (1pt) node[above] {$n$};\n'
            '\\fill (T) circle (1pt) node[right] {$t$};\n'
            '\\fill (Tp) circle (1pt) node[left] {$t\\prime$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho góc nhọn $\\widehat{mOn}$ có số đo bằng $%s^\\circ$. Xét các khẳng định về tia $Ot$ và tia đối $Ot\\prime$ của tia $Ot$:\\*\n'
            '%s' % (full_ang, hinh_ve)
        )

        # Ý a
        nb_da_1_d = '\\True Nếu $Ot$ là tia phân giác của $\\widehat{mOn}$ thì $\\widehat{mOt} = %s^\\circ$' % (half_ang)
        nb_da_1_s = 'Nếu $Ot$ là tia phân giác của $\\widehat{mOn}$ thì $\\widehat{mOt} = %s^\\circ$' % (half_ang + 10)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            'Vì $Ot$ là tia phân giác của $\\widehat{mOn}$ nên $\\widehat{mOt} = \\widehat{tOn} = \\dfrac{\\widehat{mOn}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.' % (full_ang, half_ang)
        )
        list_nb_2 = [loigiai_nb_1]

        # Ý b
        th_da_1_d = '\\True Nếu tia $Ot$ thỏa mãn $\\widehat{mOt} = \\widehat{tOn} = %s^\\circ$ thì $Ot$ là tia phân giác của $\\widehat{mOn}$' % (half_ang)
        th_da_1_s = 'Nếu tia $Ot$ thỏa mãn $\\widehat{mOt} = \\widehat{tOn} = %s^\\circ$ thì $Ot$ chưa chắc là tia phân giác của $\\widehat{mOn}$' % (half_ang)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            'Ta có $\\widehat{mOt} + \\widehat{tOn} = %s^\\circ + %s^\\circ = %s^\\circ = \\widehat{mOn}$ nên tia $Ot$ nằm giữa hai tia $Om, On$, lại có $\\widehat{mOt} = \\widehat{tOn}$ nên $Ot$ là tia phân giác của $\\widehat{mOn}$.' % (half_ang, half_ang, full_ang)
        )
        list_th_2 = [loigiai_th_1]

        # Ý c
        vd_da_1_d = '\\True Khi $Ot$ là tia phân giác của $\\widehat{mOn}$, tia đối $Ot\\prime$ của tia $Ot$ tạo với hai cạnh góc các góc $\\widehat{mOt\\prime} = \\widehat{t\\prime On} = %s^\\circ$' % (obtuse_ang)
        vd_da_1_s = 'Khi $Ot$ là tia phân giác của $\\widehat{mOn}$, tia đối $Ot\\prime$ của tia $Ot$ tạo với hai cạnh góc các góc $\\widehat{mOt\\prime} = \\widehat{t\\prime On} = %s^\\circ$' % (180 - full_ang)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Vì $Ot\\prime$ là tia đối của tia $Ot$ nên $\\widehat{mOt\\prime}$ kề bù với $\\widehat{mOt}$ và $\\widehat{t\\prime On}$ kề bù với $\\widehat{tOn}$. '
            'Suy ra $\\widehat{mOt\\prime} = \\widehat{t\\prime On} = 180^\\circ - %s^\\circ = %s^\\circ$.' % (half_ang, obtuse_ang)
        )
        list_vd_2 = [loigiai_vd_1]

        # Ý d
        vdc_da_1_d = '\\True Khẳng định "Nếu $\\widehat{mOt} = \\widehat{tOn}$ thì $Ot$ là tia phân giác của $\\widehat{mOn}$" là sai'
        vdc_da_1_s = 'Khẳng định "Nếu $\\widehat{mOt} = \\widehat{tOn}$ thì $Ot$ là tia phân giác của $\\widehat{mOn}$" là một định lí đúng'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Khẳng định trên sai vì tia đối $Ot\\prime$ của tia phân giác $Ot$ cũng thỏa mãn $\\widehat{mOt\\prime} = \\widehat{t\\prime On} = %s^\\circ$ nhưng $Ot\\prime$ không nằm trong góc $\\widehat{mOn}$ nên không phải là tia phân giác.' % (obtuse_ang)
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
