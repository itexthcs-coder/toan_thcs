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
### CÔNG CỤ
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

def bt_dang20_p2_b2_c4_hh7(self):
    # Dạng 20: Ứng dụng thực tế - Cắt gạch men hình chữ nhật theo hai đường chéo
    ab, bc, ac = random.choice([(60, 80, 100), (30, 40, 50)])
    oa = ac // 2
    chu_vi_oab = oa + oa + ab

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (D) at (0,0);\n"
        "\\coordinate (C) at (3.6,0);\n"
        "\\coordinate (B) at (3.6,2.4);\n"
        "\\coordinate (A) at (0,2.4);\n"
        "\\coordinate (O) at (1.8,1.2);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[above right] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[below left] {$D$};\n"
        "\\fill (O) circle (1pt) node[above] {$O$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Một người thợ ốp lát cắt các viên gạch men hình chữ nhật $ABCD$ có chiều rộng $AB = CD = %s\\text{ cm}$, chiều dài $BC = AD = %s\\text{ cm}$ theo hai đường chéo $AC$ và $BD$ (cắt nhau tại $O$) để ghép hoa văn trang trí. Biết $AC = BD = %s\\text{ cm}$ và $OA = OB = OC = OD = %s\\text{ cm}$. %s"
        % (ab, bc, ac, oa, tikz)
    )

    nb_da_1_d = "\\True Hai mảnh gạch tam giác lớn $\\Delta ABC$ và $\\Delta CDA$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    nb_da_1_s = "Hai mảnh gạch tam giác lớn $\\Delta ABC$ và $\\Delta DCA$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        "Xét $\\Delta ABC$ và $\\Delta CDA$ có: $AB = CD = %s\\text{ cm}$, $BC = DA = %s\\text{ cm}$, $AC$ là cạnh chung.\\\\ "
        "Vậy $\\Delta ABC = \\Delta CDA$ (c.c.c)."
        % (ab, bc)
    )

    th_da_1_d = "\\True Hai mảnh gạch đối diện nhau $\\Delta OAB$ và $\\Delta OCD$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    th_da_1_s = "Hai mảnh gạch kề nhau $\\Delta OAB$ và $\\Delta OBC$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        "Xét $\\Delta OAB$ và $\\Delta OCD$ có: $OA = OC = %s\\text{ cm}$, $OB = OD = %s\\text{ cm}$, $AB = CD = %s\\text{ cm}$.\\\\ "
        "Vậy $\\Delta OAB = \\Delta OCD$ (c.c.c)."
        % (oa, oa, ab)
    )

    vd_da_1_d = "\\True Cả $4$ mảnh gạch tam giác nhỏ $\\Delta OAB$, $\\Delta OBC$, $\\Delta OCD$, $\\Delta ODA$ không bằng nhau"
    vd_da_1_s = "Cả $4$ mảnh gạch tam giác nhỏ $\\Delta OAB$, $\\Delta OBC$, $\\Delta OCD$, $\\Delta ODA$ đều bằng nhau"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = "Tam giác $OAB$ có các cạnh là $%s\\text{ cm}, %s\\text{ cm}, %s\\text{ cm}$, còn tam giác $OBC$ có các cạnh là $%s\\text{ cm}, %s\\text{ cm}, %s\\text{ cm}$ ($%s \\neq %s$) nên chúng không bằng nhau." % (oa, oa, ab, oa, oa, bc, ab, bc)

    vdc_da_1_d = "\\True Chu vi mỗi mảnh gạch $\\Delta OAB$ và $\\Delta OCD$ đều bằng $%s\\text{ cm}$" % chu_vi_oab
    vdc_da_1_s = "Chu vi mỗi mảnh gạch $\\Delta OAB$ và $\\Delta OCD$ đều bằng $%s\\text{ cm}$" % (chu_vi_oab + 20)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = "Vì $\\Delta OAB = \\Delta OCD$ nên chu vi của chúng bằng nhau và bằng $OA + OB + AB = %s + %s + %s = %s\\text{ cm}$." % (oa, oa, ab, chu_vi_oab)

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

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n"
        + str(noidungcauhoi) + "\n"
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
        "\\end{ex}\n \\end{minipage}\n\n"
    )
    return content
