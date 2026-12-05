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

def bt_dang5_p2_b3_c2_ds7(self):
    # Dạng 5: Dựng hình và xác định tọa độ điểm biểu diễn số vô tỉ trên trục số
    pairs = [(1, 2, 5, 2, 3), (2, 3, 13, 3, 4), (1, 3, 10, 3, 4), (2, 4, 20, 4, 5)]
    u, v, d_sq, k_low, k_high = random.choice(pairs)

    tikz_code = """\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\draw[->, line width=1pt] (-4.5,0) -- (4.5,0) node[below] {$x$};
    \\coordinate (O) at (0,0);
    \\coordinate (A) at (2,0);
    \\coordinate (B) at (2,3);
    \\coordinate (C) at (0,3);
    \\coordinate (M) at (-3.6,0);
    \\coordinate (N) at (3.6,0);
    \\draw[line width=1pt] (O)--(A)--(B)--(C)--cycle;
    \\draw[line width=1pt] (O)--(B);
    \\draw[line width=1pt, dashed] (O) circle (3.6055);
    \\fill (O) circle (1pt) node[below left] {$O$};
    \\fill (A) circle (1pt) node[below] {$A$};
    \\fill (B) circle (1pt) node[above right] {$B$};
    \\fill (C) circle (1pt) node[left] {$C$};
    \\fill (M) circle (1pt) node[below left] {$M$};
    \\fill (N) circle (1pt) node[below right] {$N$};
\\end{tikzpicture}
\\end{center}"""

    noidungcauhoi = ("""Trên trục số nằm ngang gốc $O$, dựng hình chữ nhật $OABC$ sao cho cạnh $OA$ nằm trên tia $Ox$ có độ dài bằng $%s$ đơn vị và cạnh $OC$ vuông góc với $Ox$ có độ dài bằng $%s$ đơn vị. Vẽ đường tròn tâm $O$ bán kính $OB$, cắt trục số tại hai điểm $M$ (nằm bên trái $O$) và $N$ (nằm bên phải $O$). Biết rằng tam giác vuông có hai cạnh góc vuông bằng $%s$ và $%s$ thì cạnh huyền bằng $\\sqrt{%s}$. Xét tính đúng sai của các khẳng định sau:%s""" % (u, v, u, v, d_sq, tikz_code))

    nb_da_1_d = "\\True Độ dài đoạn thẳng $OB$ bằng $\\sqrt{%s}$ đơn vị" % (d_sq)
    nb_da_1_s = "Độ dài đoạn thẳng $OB$ bằng $%s$ đơn vị" % (u + v)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ("""Tam giác $OAB$ vuông tại $A$ có $OA = %s$ và $AB = OC = %s$ nên độ dài cạnh huyền $OB = \\sqrt{%s}$ đơn vị.""" % (u, v, d_sq))

    th_da_1_d = "\\True Điểm $N$ biểu diễn số thực $\\sqrt{%s}$" % (d_sq)
    th_da_1_s = "Điểm $N$ biểu diễn số thực $-\\sqrt{%s}$" % (d_sq)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ("""Vì $N$ nằm trên đường tròn tâm $O$ bán kính $OB = \\sqrt{%s}$ và nằm bên phải gốc $O$ (trên tia $Ox$) nên điểm $N$ biểu diễn số thực dương $\\sqrt{%s}$.""" % (d_sq, d_sq))

    vd_da_1_d = "\\True Điểm $M$ nằm giữa hai điểm biểu diễn số $-%s$ và $-%s$" % (k_high, k_low)
    vd_da_1_s = "Điểm $M$ nằm bên trái điểm biểu diễn số $-%s$" % (k_high)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ("""Điểm $M$ nằm bên trái gốc $O$ và cách $O$ một khoảng $OM = OB = \\sqrt{%s}$ nên $M$ biểu diễn số $-\\sqrt{%s}$. \\ Ta có $%s < %s < %s$ nên $%s < \\sqrt{%s} < %s$, suy ra $-%s < -\\sqrt{%s} < -%s$. Vậy điểm $M$ nằm giữa hai điểm biểu diễn số $-%s$ và $-%s$.""" % (d_sq, d_sq, k_low**2, d_sq, k_high**2, k_low, d_sq, k_high, k_high, d_sq, k_low, k_high, k_low))

    vdc_da_1_s = "\\True Khoảng cách giữa hai điểm $M$ và $N$ bằng $%s$ đơn vị" % (d_sq)
    vdc_da_1_d = "Khoảng cách giữa hai điểm $M$ và $N$ bằng $2\\sqrt{%s}$ đơn vị" % (d_sq)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ("""Hai điểm $M$ và $N$ nằm về hai phía của gốc $O$ và cách đều $O$ một khoảng bằng $\\sqrt{%s}$ nên khoảng cách giữa $M$ và $N$ là $MN = OM + ON = \\sqrt{%s} + \\sqrt{%s} = 2\\sqrt{%s}$ đơn vị.""" % (d_sq, d_sq, d_sq, d_sq))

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
