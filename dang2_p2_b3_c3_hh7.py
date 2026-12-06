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

def bt_dang2_p2_b3_c3_hh7(self):
    # Dạng 2: Suy luận giao điểm từ tiên đề Euclid và hệ quả đường thẳng cắt hai đường thẳng song song
    cfg = random.choice([('a', 'b', 'c', 'd', 'I', 'M'), ('m', 'n', 'p', 'q', 'K', 'E'), ('x', 'y', 'z', 't', 'A', 'B')])
    a, b, c, d, I, M = cfg

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A1) at (0,2);\n'
        '\\coordinate (A2) at (6,2);\n'
        '\\coordinate (B1) at (0,0);\n'
        '\\coordinate (B2) at (6,0);\n'
        '\\coordinate (C1) at (1.2,-0.7);\n'
        '\\coordinate (C2) at (4.5,2.8);\n'
        '\\coordinate (%s) at (intersection of A1--A2 and C1--C2);\n'
        '\\coordinate (J) at (intersection of B1--B2 and C1--C2);\n'
        '\\coordinate (%s) at (4.8,0);\n'
        '\\draw[line width=1pt] (A1)--(A2) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (B1)--(B2) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (C1)--(C2) node[above right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (J) circle (1pt);\n'
        '\\fill (%s) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (I, M, a, b, c, I, I, M, M)

    noidungcauhoi = (
        'Cho ba đường thẳng phân biệt $%s, %s, %s$ thỏa mãn $%s // %s$ và đường thẳng $%s$ cắt đường thẳng $%s$ tại điểm $%s$. Gọi $%s$ là một điểm bất kỳ thuộc đường thẳng $%s$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau:\\*\n%s'
        % (a, b, c, a, b, c, a, I, M, b, tikz)
    )

    list_nb_da_1 = [
        '\\True Đường thẳng $%s$ cắt đường thẳng $%s$ tại một điểm duy nhất' % (c, b),
        'Đường thẳng $%s$ song song với đường thẳng $%s$' % (c, b)
    ]
    loigiai_nb_1 = (
        'Theo hệ quả của tiên đề Euclid, nếu một đường thẳng cắt một trong hai đường thẳng song song thì nó cũng cắt đường thẳng còn lại. Vì $%s // %s$ và $%s$ cắt $%s$ tại $%s$ nên $%s$ cắt $%s$ tại một điểm duy nhất.'
        % (a, b, c, a, I, c, b)
    )

    list_th_da_1 = [
        '\\True Qua điểm $%s$, đường thẳng đi qua $%s$ và song song với đường thẳng $%s$ chính là đường thẳng $%s$' % (M, M, a, b),
        'Qua điểm $%s$, có thể vẽ được một đường thẳng khác $%s$ mà vẫn song song với đường thẳng $%s$' % (M, b, a)
    ]
    loigiai_th_1 = (
        'Vì $%s // %s$ và điểm $%s$ thuộc đường thẳng $%s$ nên đường thẳng $%s$ đi qua $%s$ và song song với $%s$. Theo tiên đề Euclid, đường thẳng này là duy nhất.'
        % (a, b, M, b, b, M, a)
    )

    list_vd_da_1 = [
        '\\True Điểm $%s$ không thể nằm trên đường thẳng $%s$' % (I, b),
        'Điểm $%s$ có thể đồng thời thuộc cả hai đường thẳng $%s$ và $%s$' % (I, a, b)
    ]
    loigiai_vd_1 = (
        'Hai đường thẳng song song $%s$ và $%s$ không có điểm chung nào. Vì điểm $%s$ thuộc đường thẳng $%s$ nên $%s$ không thể nằm trên đường thẳng $%s$.'
        % (a, b, I, a, I, b)
    )

    list_vdc_da_1 = [
        '\\True Nếu đường thẳng $%s$ đi qua $%s$ và $%s \\neq %s$ thì đường thẳng $%s$ luôn cắt đường thẳng $%s$' % (d, I, d, a, d, b),
        'Nếu đường thẳng $%s$ đi qua $%s$ và $%s \\neq %s$ thì đường thẳng $%s$ vẫn có thể song song với đường thẳng $%s$' % (d, I, d, a, d, b)
    ]
    loigiai_vdc_1 = (
        'Theo tiên đề Euclid, qua điểm $%s$ nằm ngoài đường thẳng $%s$ chỉ có duy nhất một đường thẳng song song với $%s$, đó chính là đường thẳng $%s$. Do đó mọi đường thẳng $%s$ đi qua $%s$ và khác $%s$ đều không thể song song với $%s$, suy ra $%s$ luôn cắt $%s$.'
        % (I, b, b, a, d, I, a, b, d, b)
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
