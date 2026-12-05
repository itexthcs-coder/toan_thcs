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

def bt_dang6_p2_b3_c2_ds7(self):
    # Dạng 6: Vị trí tương đối của các điểm trên trục số thực
    labels_set = random.choice([("A", "B", "C", "a", "b", "c"), ("M", "N", "P", "m", "n", "p")])
    pA, pB, pC, va, vb, vc = labels_set

    tikz_code = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\draw[->, line width=1pt] (-4.5,0) -- (4.5,0);
    \\coordinate (A) at (-3.5,0);
    \\coordinate (O) at (0,0);
    \\coordinate (B) at (1.5,0);
    \\coordinate (C) at (2.8,0);
    \\fill (A) circle (1pt) node[above] {$%s$} node[below] {$%s$};
    \\fill (O) circle (1pt) node[above] {$O$} node[below] {$0$};
    \\fill (B) circle (1pt) node[above] {$%s$} node[below] {$%s$};
    \\fill (C) circle (1pt) node[above] {$%s$} node[below] {$%s$};
\\end{tikzpicture}
\\end{center}""" % (pA, va, pB, vb, pC, vc)

    noidungcauhoi = ("""Trên trục số thực nằm ngang, ba điểm $%s, %s, %s$ lần lượt biểu diễn các số thực $%s, %s, %s$ thỏa mãn $%s < 0 < %s < %s$ và $|%s| > %s$. Xét tính đúng sai của các khẳng định sau:%s""" % (pA, pB, pC, va, vb, vc, va, vb, vc, va, vc, tikz_code))

    nb_da_1_d = "\\True Điểm $%s$ nằm bên trái gốc $O$, còn điểm $%s$ nằm giữa gốc $O$ và điểm $%s$" % (pA, pB, pC)
    nb_da_1_s = "Điểm $%s$ nằm bên phải gốc $O$, còn điểm $%s$ nằm bên trái gốc $O$" % (pA, pB)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ("""Vì $%s < 0$ nên điểm $%s$ nằm trước (bên trái) gốc $O$. Vì $0 < %s < %s$ nên điểm $%s$ nằm sau gốc $O$ và nằm trước điểm $%s$, tức là nằm giữa $O$ và $%s$.""" % (va, pA, vb, vc, pB, pC, pC))

    th_da_1_d = "\\True Khoảng cách từ điểm $%s$ đến gốc $O$ lớn hơn khoảng cách từ điểm $%s$ đến gốc $O$" % (pA, pC)
    th_da_1_s = "Khoảng cách từ điểm $%s$ đến gốc $O$ bé hơn khoảng cách từ điểm $%s$ đến gốc $O$" % (pA, pC)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ("""Khoảng cách từ điểm $%s$ đến gốc $O$ là $|%s|$, khoảng cách từ điểm $%s$ đến gốc $O$ là $|%s| = %s$ (do $%s > 0$). Vì $|%s| > %s$ nên khoảng cách từ $%s$ đến $O$ lớn hơn khoảng cách từ $%s$ đến $O$.""" % (pA, va, pC, vc, vc, vc, va, vc, pA, pC))

    vd_da_1_s = "\\True Số đối của $%s$ là một số thực nằm bên trái điểm $%s$" % (va, pC)
    vd_da_1_d = "Số đối của $%s$ là một số thực nằm bên phải điểm $%s$" % (va, pC)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ("""Vì $%s < 0$ nên số đối của $%s$ là $-%s = |%s| > 0$. Mà $|%s| > %s$ nên $-%s > %s$, do đó điểm biểu diễn số $-%s$ nằm sau (bên phải) điểm $%s$.""" % (va, va, va, va, va, vc, va, vc, va, pC))

    vdc_da_1_d = "\\True Thứ tự sắp xếp từ bé đến lớn của bốn số $%s, -%s, 0, -%s$ là $%s < -%s < -%s < 0$" % (va, vb, vc, va, vc, vb)
    vdc_da_1_s = "Thứ tự sắp xếp từ bé đến lớn của bốn số $%s, -%s, 0, -%s$ là $-%s < -%s < %s < 0$" % (va, vb, vc, vc, vb, va)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ("""Ta có $|%s| > %s > %s > 0$. Trong các số âm, số nào có giá trị tuyệt đối lớn hơn thì bé hơn nên $-|%s| < -%s < -%s < 0$. Vì $%s < 0$ nên $-|%s| = %s$, suy ra $%s < -%s < -%s < 0$.""" % (va, vc, vb, va, vc, vb, va, va, va, va, vc, vb))

    def count_true_answers(answers):
        return sum("\\True" in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)

    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)

    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)

    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
    random.shuffle(combined_vdc)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ("\\begin{minipage}{\\textwidth} \n"
               "\\begin{ex}\n" + str(noidungcauhoi) + "\n"
               "\\choiceTFn \n"
               "{" + str(shuffled_answers_nb[0]) + "}\n"
               "{" + str(shuffled_answers_th[0]) + "}\n"
               "{" + str(shuffled_answers_vd[0]) + "}\n"
               "{" + str(shuffled_answers_vdc[0]) + "}\n"
               "\\loigiai{ \n"
               "\\begin{enumEX}[a)]{1} \n"
               "\\item " + str(shuffled_solutions_nb[0]) + "\n"
               "\\item " + str(shuffled_solutions_th[0]) + "\n"
               "\\item " + str(shuffled_solutions_vd[0]) + "\n"
               "\\item " + str(shuffled_solutions_vdc[0]) + "\n"
               "\\end{enumEX}} \n"
               "\\end{ex}\n \\end{minipage}\n\n")
    return content
