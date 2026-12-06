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

def bt_dang6_p2_b3_c3_hh7(self):
    # Dạng 6: Tính chất tia phân giác của cặp góc so le trong
    g = random.choice([60, 70, 80, 90, 100, 110])
    half_g = g // 2
    kb_g = 180 - g

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (X) at (0,2.4);\n'
        '\\coordinate (Y) at (6,2.4);\n'
        '\\coordinate (Z) at (0,0);\n'
        '\\coordinate (T) at (6,0);\n'
        '\\coordinate (U) at (1.5,-0.6);\n'
        '\\coordinate (V) at (4.5,3);\n'
        '\\coordinate (A) at (intersection of X--Y and U--V);\n'
        '\\coordinate (B) at (intersection of Z--T and U--V);\n'
        '\\coordinate (M) at (5.3,1.2);\n'
        '\\coordinate (N) at (0.7,1.2);\n'
        '\\draw[line width=1pt] (X) node[left] {$x$} -- (Y) node[right] {$y$};\n'
        '\\draw[line width=1pt] (Z) node[left] {$z$} -- (T) node[right] {$t$};\n'
        '\\draw[line width=1pt] (U) node[below left] {$u$} -- (V) node[above right] {$v$};\n'
        '\\draw[line width=1pt] (A)--(M) node[right] {$m$};\n'
        '\\draw[line width=1pt] (B)--(N) node[left] {$n$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hai đường thẳng song song $xy$ và $zt$. Đường thẳng $uv$ cắt $xy$ tại $A$ và cắt $zt$ tại $B$. Kẻ tia $Am$ là tia phân giác của góc $\\widehat{yAB}$, kẻ tia $Bn$ là tia phân giác của góc $\\widehat{zBA}$ (hai tia $Am, Bn$ nằm về hai phía đối với đường thẳng $uv$). Biết $\\widehat{yAB} = %s^\\circ$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau:\\*\n%s'
        % (g, tikz)
    )

    list_nb_da_1 = [
        '\\True Số đo góc $\\widehat{zBA}$ bằng $%s^\\circ$' % g,
        'Số đo góc $\\widehat{zBA}$ bằng $%s^\\circ$' % kb_g
    ]
    loigiai_nb_1 = (
        'Vì $xy // zt$ nên hai góc so le trong $\\widehat{zBA}$ và $\\widehat{yAB}$ bằng nhau, suy ra $\\widehat{zBA} = \\widehat{yAB} = %s^\\circ$.'
        % g
    )

    list_th_da_1 = [
        '\\True Số đo góc $\\widehat{mAB}$ bằng $%s^\\circ$' % half_g,
        'Số đo góc $\\widehat{mAB}$ bằng $%s^\\circ$' % g
    ]
    loigiai_th_1 = (
        'Vì tia $Am$ là tia phân giác của góc $\\widehat{yAB}$ nên $\\widehat{mAB} = \\dfrac{1}{2}\\widehat{yAB} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.'
        % (g, half_g)
    )

    list_vd_da_1 = [
        '\\True Hai góc $\\widehat{mAB}$ và $\\widehat{nBA}$ ở vị trí so le trong và có số đo bằng nhau',
        'Hai góc $\\widehat{mAB}$ và $\\widehat{nBA}$ ở vị trí đồng vị'
    ]
    loigiai_vd_1 = (
        'Tương tự, tia $Bn$ là tia phân giác của góc $\\widehat{zBA}$ nên $\\widehat{nBA} = \\dfrac{1}{2}\\widehat{zBA} = %s^\\circ$. Hai góc $\\widehat{mAB}$ và $\\widehat{nBA}$ nằm ở hai phía của đường thẳng $uv$ và nằm giữa hai đường thẳng chứa $Am, Bn$ nên ở vị trí so le trong và cùng bằng $%s^\\circ$.'
        % (half_g, half_g)
    )

    list_vdc_da_1 = [
        '\\True Hai tia $Am$ và $Bn$ song song với nhau',
        'Hai tia $Am$ và $Bn$ cắt nhau tại một điểm'
    ]
    loigiai_vdc_1 = (
        'Vì hai góc $\\widehat{mAB}$ và $\\widehat{nBA}$ ở vị trí so le trong và $\\widehat{mAB} = \\widehat{nBA} = %s^\\circ$ nên theo dấu hiệu nhận biết hai đường thẳng song song, hai tia $Am$ và $Bn$ song song với nhau.'
        % half_g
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
