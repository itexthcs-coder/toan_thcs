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

def bt_dang12_p2_b3_c3_hh7(self):
    # Dạng 12: Hai góc có cạnh tương ứng song song
    g = random.choice([45, 50, 55, 60, 65, 70])
    kb = 180 - g

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (X) at (5.5,0);\n'
        '\\coordinate (Y) at (3.2,3.4);\n'
        '\\coordinate (A) at (2.2,1.1);\n'
        '\\coordinate (Z) at (5.8,1.1);\n'
        '\\coordinate (T) at (3.8,2.8);\n'
        '\\coordinate (Tp) at (1.2,0.04);\n'
        '\\coordinate (M) at (intersection of O--Y and A--Z);\n'
        '\\draw[line width=1pt] (O)--(X) node[right] {$x$};\n'
        '\\draw[line width=1pt] (O)--(Y) node[above] {$y$};\n'
        '\\draw[line width=1pt] (A)--(Z) node[right] {$z$};\n'
        '\\draw[line width=1pt] (Tp) node[below] {$t\\prime$} -- (T) node[above] {$t$};\n'
        '\\fill (O) circle (1pt) node[below left] {$O$};\n'
        '\\fill (A) circle (1pt) node[below right] {$A$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\node at (0.85,0.32) {$%s^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % g

    noidungcauhoi = (
        'Cho góc nhọn $\\widehat{xOy} = %s^\\circ$. Lấy điểm $A$ nằm trong góc $\\widehat{xOy}$. Từ $A$ kẻ tia $Az // Ox$ (cùng chiều với $Ox$) và đường thẳng $tt\\prime$ đi qua $A$ song song với $Oy$ (tia $At$ cùng chiều với $Oy$, tia $At\\prime$ là tia đối của tia $At$). Gọi $M$ là giao điểm của tia $Oy$ và đường thẳng chứa tia $Az$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (g, tikz)
    )

    list_nb_da_1 = [
        '\\True Đường thẳng chứa tia $Az$ cắt tia $Oy$ tại một điểm $M$',
        'Đường thẳng chứa tia $Az$ không cắt tia $Oy$'
    ]
    loigiai_nb_1 = (
        'Vì hai tia $Ox$ và $Oy$ cắt nhau tại $O$ và đường thẳng chứa tia $Az$ song song với $Ox$ nên theo hệ quả tiên đề Euclid, đường thẳng chứa tia $Az$ cắt đường thẳng chứa tia $Oy$ tại điểm $M$ nằm trên tia $Oy$.'
    )

    list_th_da_1 = [
        '\\True Số đo góc $\\widehat{zMy}$ bằng $%s^\\circ$' % g,
        'Số đo góc $\\widehat{zMy}$ bằng $%s^\\circ$' % kb
    ]
    loigiai_th_1 = (
        'Vì $Az // Ox$ nên hai góc đồng vị $\\widehat{zMy}$ và $\\widehat{xOy}$ bằng nhau, suy ra $\\widehat{zMy} = \\widehat{xOy} = %s^\\circ$.'
        % g
    )

    list_vd_da_1 = [
        '\\True Số đo góc $\\widehat{zAt}$ bằng $%s^\\circ$' % g,
        'Số đo góc $\\widehat{zAt}$ bằng $%s^\\circ$' % kb
    ]
    loigiai_vd_1 = (
        'Vì $At // Oy$ nên hai góc đồng vị $\\widehat{zAt}$ và $\\widehat{zMy}$ bằng nhau, suy ra $\\widehat{zAt} = \\widehat{zMy} = %s^\\circ$.'
        % g
    )

    list_vdc_da_1 = [
        '\\True Số đo góc $\\widehat{zAt\\prime}$ bằng $%s^\\circ$' % kb,
        'Số đo góc $\\widehat{zAt\\prime}$ bằng $%s^\\circ$' % g
    ]
    loigiai_vdc_1 = (
        'Vì $At\\prime$ là tia đối của tia $At$ nên $\\widehat{zAt\\prime}$ và $\\widehat{zAt}$ là hai góc kề bù. Suy ra $\\widehat{zAt\\prime} = 180^\\circ - %s^\\circ = %s^\\circ$.'
        % (g, kb)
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
