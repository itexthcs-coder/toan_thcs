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

def bt_dang7_p2_b3_c3_hh7(self):
    # Dạng 7: Kết hợp quan hệ vuông góc với hai đường thẳng song song và tính góc
    g1 = random.choice([25, 30, 35, 40, 50, 55])
    g2 = 90 - g1

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A1) at (0,2.4);\n'
        '\\coordinate (A2) at (6,2.4);\n'
        '\\coordinate (B1) at (0,0);\n'
        '\\coordinate (B2) at (6,0);\n'
        '\\coordinate (A) at (1.5,2.4);\n'
        '\\coordinate (B) at (1.5,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\draw[line width=1pt] (A1)--(A2) node[right] {$a$};\n'
        '\\draw[line width=1pt] (B1)--(B2) node[right] {$b$};\n'
        '\\draw[line width=1pt] (1.5,3) node[above] {$c$} -- (1.5,-0.6);\n'
        '\\draw[line width=1pt] (1.1,2.8) node[above left] {$d$} -- (5.2,-0.5);\n'
        '\\draw[line width=1pt] (1.5,2.15) -- (1.75,2.15) -- (1.75,2.4);\n'
        '\\fill (A) circle (1pt) node[above right] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\node at (1.85,1.4) {$%s^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % g1

    noidungcauhoi = (
        'Cho hình vẽ có $a // b$, đường thẳng $c$ vuông góc với đường thẳng $a$ tại $A$ và cắt $b$ tại $B$. Một đường thẳng $d$ đi qua $A$ cắt $b$ tại $C$ sao cho $\\widehat{BAC} = %s^\\circ$. Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (g1, tikz)
    )

    list_nb_da_1 = [
        '\\True Đường thẳng $c$ vuông góc với đường thẳng $b$ tại $B$',
        'Đường thẳng $c$ không vuông góc với đường thẳng $b$'
    ]
    loigiai_nb_1 = (
        'Theo tính chất của hai đường thẳng song song, một đường thẳng vuông góc với một trong hai đường thẳng song song thì nó cũng vuông góc với đường thẳng kia. Vì $a // b$ và $c \\perp a$ nên $c \\perp b$ tại $B$.'
    )

    list_th_da_1 = [
        '\\True Số đo góc $\\widehat{ACB}$ bằng $%s^\\circ$' % g2,
        'Số đo góc $\\widehat{ACB}$ bằng $%s^\\circ$' % g1
    ]
    loigiai_th_1 = (
        'Vì $c \\perp a$ tại $A$ nên góc tạo bởi tia $AB$ và phần đường thẳng $a$ chứa tia nằm cùng phía với $C$ bằng $90^\\circ$. Do đó góc nhọn tạo bởi $AC$ và đường thẳng $a$ (về phía $C$) bằng $90^\\circ - %s^\\circ = %s^\\circ$. Vì $a // b$ nên góc $\\widehat{ACB}$ bằng $%s^\\circ$ (hai góc so le trong).'
        % (g1, g2, g2)
    )

    list_vd_da_1 = [
        '\\True Tổng số đo hai góc $\\widehat{ACB}$ và $\\widehat{BAC}$ bằng $90^\\circ$',
        'Tổng số đo hai góc $\\widehat{ACB}$ và $\\widehat{BAC}$ bằng $100^\\circ$'
    ]
    loigiai_vd_1 = (
        'Ta có $\\widehat{ACB} + \\widehat{BAC} = %s^\\circ + %s^\\circ = 90^\\circ$.'
        % (g2, g1)
    )

    list_vdc_da_1 = [
        '\\True Nếu kẻ đường thẳng $e$ đi qua $C$ và vuông góc với $b$ thì $e // c$',
        'Nếu kẻ đường thẳng $e$ đi qua $C$ và vuông góc với $b$ thì $e$ cắt $c$'
    ]
    loigiai_vdc_1 = (
        'Vì đường thẳng $e$ và đường thẳng $c$ là hai đường thẳng phân biệt cùng vuông góc với đường thẳng $b$ nên $e // c$.'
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
