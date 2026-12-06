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

def bt_dang18_p2_b2_c4_hh7(self):
    # Dạng 18: Ứng dụng thực tế - Cân bằng cánh diều thủ công hình tứ giác ABCD
    ab = random.choice([45, 50, 55])
    bc = random.choice([65, 70, 75])
    goc_BAD = random.choice([70, 74, 80])
    goc_BCD = random.choice([50, 56, 60])
    goc_ABC = 180 - (goc_BAD // 2) - (goc_BCD // 2)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,2.2);\n"
        "\\coordinate (B) at (-1.6,0.7);\n"
        "\\coordinate (D) at (1.6,0.7);\n"
        "\\coordinate (C) at (0,-2.2);\n"
        "\\coordinate (O) at (0,0.7);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n"
        "\\fill (A) circle (1pt) node[above] {$A$};\n"
        "\\fill (B) circle (1pt) node[left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below] {$C$};\n"
        "\\fill (D) circle (1pt) node[right] {$D$};\n"
        "\\fill (O) circle (1pt) node[below right] {$O$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Để làm một chiếc diều giấy có dạng tứ giác $ABCD$ bay cân bằng, hai cánh diều bên trái và bên phải phải bằng nhau. Bạn Minh dùng hai thanh tre thẳng làm khung: thanh dọc $AC$ và thanh ngang $BD$ cắt nhau tại trung điểm $O$ của $BD$ sao cho $AB = AD = %s\\text{ cm}$, $CB = CD = %s\\text{ cm}$. Biết góc đỉnh đầu diều $\\widehat{BAD} = %s^\\circ$ và góc đuôi diều $\\widehat{BCD} = %s^\\circ$. %s"
        % (ab, bc, goc_BAD, goc_BCD, tikz)
    )

    nb_da_1_d = "\\True Hai nửa cánh diều $\\Delta ABC$ và $\\Delta ADC$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    nb_da_1_s = "Hai nửa cánh diều $\\Delta ABC$ và $\\Delta CDA$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        "Xét $\\Delta ABC$ và $\\Delta ADC$ có: $AB = AD = %s\\text{ cm}$, $CB = CD = %s\\text{ cm}$, $AC$ là cạnh chung.\\\\ "
        "Vậy $\\Delta ABC = \\Delta ADC$ (c.c.c)."
        % (ab, bc)
    )

    th_da_1_d = "\\True Hai phần đầu diều $\\Delta ABO$ và $\\Delta ADO$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    th_da_1_s = "Hai phần đầu diều $\\Delta ABO$ và $\\Delta CDO$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        "Xét $\\Delta ABO$ và $\\Delta ADO$ có: $AB = AD = %s\\text{ cm}$, $OB = OD$ (vì $O$ là trung điểm của $BD$), $AO$ là cạnh chung.\\\\ "
        "Vậy $\\Delta ABO = \\Delta ADO$ (c.c.c)."
        % ab
    )

    vd_da_1_d = "\\True Hai thanh tre $AC$ và $BD$ vuông góc với nhau tại $O$"
    vd_da_1_s = "Hai thanh tre $AC$ và $BD$ cắt nhau tạo thành góc nhọn $60^\\circ$"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = "Vì $\\Delta ABO = \\Delta ADO$ nên $\\widehat{AOB} = \\widehat{AOD}$. Mà $\\widehat{AOB} + \\widehat{AOD} = 180^\\circ$ (hai góc kề bù) nên $\\widehat{AOB} = 90^\\circ$, suy ra $AC \\perp BD$."

    vdc_da_1_d = "\\True Số đo góc ở mỗi bên cánh diều $\\widehat{ABC}$ và $\\widehat{ADC}$ đều bằng $%s^\\circ$" % goc_ABC
    vdc_da_1_s = "Số đo góc ở mỗi bên cánh diều $\\widehat{ABC}$ và $\\widehat{ADC}$ đều bằng $%s^\\circ$" % (goc_ABC + 10)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        "Vì $\\Delta ABC = \\Delta ADC$ nên $\\widehat{BAC} = \\dfrac{\\widehat{BAD}}{2} = %s^\\circ$ và $\\widehat{BCA} = \\dfrac{\\widehat{BCD}}{2} = %s^\\circ$.\\\\ "
        "Xét $\\Delta ABC$ có $\\widehat{ABC} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$. Vậy $\\widehat{ADC} = \\widehat{ABC} = %s^\\circ$."
        % (goc_BAD // 2, goc_BCD // 2, goc_BAD // 2, goc_BCD // 2, goc_ABC, goc_ABC)
    )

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
