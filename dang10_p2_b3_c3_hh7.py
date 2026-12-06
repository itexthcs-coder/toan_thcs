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

def bt_dang10_p2_b3_c3_hh7(self):
    # Dạng 10: Tính chất bắc cầu của ba đường thẳng song song kết hợp cắt tuyến
    alpha = random.choice([55, 60, 62, 65, 70, 75])
    beta = 180 - alpha

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D1L) at (0,2.8);\n'
        '\\coordinate (D1R) at (6,2.8);\n'
        '\\coordinate (D2L) at (0,1.4);\n'
        '\\coordinate (D2R) at (6,1.4);\n'
        '\\coordinate (D3L) at (0,0);\n'
        '\\coordinate (D3R) at (6,0);\n'
        '\\coordinate (T1) at (1.5,-0.6);\n'
        '\\coordinate (T2) at (4.5,3.4);\n'
        '\\coordinate (A) at (intersection of D1L--D1R and T1--T2);\n'
        '\\coordinate (B) at (intersection of D2L--D2R and T1--T2);\n'
        '\\coordinate (C) at (intersection of D3L--D3R and T1--T2);\n'
        '\\draw[line width=1pt] (D1L)--(D1R) node[right] {$d_1$};\n'
        '\\draw[line width=1pt] (D2L)--(D2R) node[right] {$d_2$};\n'
        '\\draw[line width=1pt] (D3L)--(D3R) node[right] {$d_3$};\n'
        '\\draw[line width=1pt] (T1)--(T2) node[above right] {$\\Delta$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above left] {$C$};\n'
        '\\node at (4.4,3.05) {$%s^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % alpha

    noidungcauhoi = (
        'Cho ba đường thẳng phân biệt $d_1, d_2, d_3$ biết $d_1 // d_2$ và $d_2 // d_3$. Đường thẳng $\\Delta$ cắt $d_1, d_2, d_3$ lần lượt tại $A, B, C$. Biết góc nhọn tạo bởi $\\Delta$ và $d_1$ bằng $%s^\\circ$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (alpha, tikz)
    )

    list_nb_da_1 = [
        '\\True Đường thẳng $d_1$ song song với đường thẳng $d_3$',
        'Đường thẳng $d_1$ cắt đường thẳng $d_3$ tại một điểm'
    ]
    loigiai_nb_1 = (
        'Hai đường thẳng phân biệt $d_1$ và $d_3$ cùng song song với đường thẳng thứ ba $d_2$ nên $d_1 // d_3$.'
    )

    list_th_da_1 = [
        '\\True Tại giao điểm $B$, góc tù tạo bởi $\\Delta$ và $d_2$ có số đo bằng $%s^\\circ$' % beta,
        'Tại giao điểm $B$, góc tù tạo bởi $\\Delta$ và $d_2$ có số đo bằng $%s^\\circ$' % (beta - 10)
    ]
    loigiai_th_1 = (
        'Vì $d_1 // d_2$ nên góc nhọn tạo bởi $\\Delta$ và $d_2$ tại $B$ bằng góc nhọn tại $A$ (hai góc đồng vị) và bằng $%s^\\circ$. Góc tù tại $B$ kề bù với góc nhọn này nên có số đo bằng $180^\\circ - %s^\\circ = %s^\\circ$.'
        % (alpha, alpha, beta)
    )

    list_vd_da_1 = [
        '\\True Tại giao điểm $C$, mọi góc nhọn tạo bởi $\\Delta$ và $d_3$ đều bằng $%s^\\circ$' % alpha,
        'Tại giao điểm $C$, góc nhọn tạo bởi $\\Delta$ và $d_3$ bằng $%s^\\circ$' % beta
    ]
    loigiai_vd_1 = (
        'Vì $d_1 // d_3$ nên tại $C$, góc đồng vị với góc nhọn tại $A$ bằng $%s^\\circ$, góc nhọn còn lại tại $C$ đối đỉnh với nó nên cũng bằng $%s^\\circ$.'
        % (alpha, alpha)
    )

    list_vdc_da_1 = [
        '\\True Tổng một góc nhọn tại $A$ và một góc tù tại $C$ luôn bằng $180^\\circ$',
        'Tổng một góc nhọn tại $A$ và một góc tù tại $C$ luôn khác $180^\\circ$'
    ]
    loigiai_vdc_1 = (
        'Mỗi góc nhọn tại $A$ đều bằng $%s^\\circ$ và mỗi góc tù tại $C$ đều bằng $%s^\\circ$ nên tổng của chúng luôn bằng $%s^\\circ + %s^\\circ = 180^\\circ$.'
        % (alpha, beta, alpha, beta)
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
