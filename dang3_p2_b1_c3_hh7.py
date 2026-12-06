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

def bt_dang3_p2_b1_c3_hh7(self):
    # Dạng 3: Tia phân giác của góc bẹt và khái niệm hai đường thẳng vuông góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ten_dinh = random.choice(['O', 'I', 'M', 'A'])
        tia1 = random.choice(['m', 'x', 'a', 'u'])
        tia2 = random.choice(['n', 'y', 'b', 'v'])
        tia3 = random.choice(['t', 'z', 'c', 'w'])
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (M) at (-2.4,0);\n"
            "\\coordinate (N) at (2.4,0);\n"
            "\\coordinate (T) at (0,2.2);\n"
            "\\draw[line width=1pt] (M)--(N) (O)--(T);\n"
            "\\draw[line width=1pt] (-0.25,0)--(-0.25,0.25)--(0,0.25);\n"
            "\\fill (O) circle (1pt) node[below] {$%s$};\n"
            "\\node[left] at (M) {$%s$};\n"
            "\\node[right] at (N) {$%s$};\n"
            "\\node[above] at (T) {$%s$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
            % (ten_dinh, tia1, tia2, tia3)
        )
        
        noidungcauhoi = (
            "Cho góc bẹt $\\widehat{%s%s%s}$ và tia $%s%s$ sao cho $\\widehat{%s%s%s} = 90^\\circ$ (như hình vẽ).%s"
            % (tia1, ten_dinh, tia2, ten_dinh, tia3, tia1, ten_dinh, tia3, hinh_ve)
        )
        
        da_a_d = "\\True Tia $%s%s$ nằm giữa hai tia $%s%s$ và $%s%s$" % (ten_dinh, tia3, ten_dinh, tia1, ten_dinh, tia2)
        da_a_s = "Tia $%s%s$ nằm giữa hai tia $%s%s$ và $%s%s$" % (ten_dinh, tia1, ten_dinh, tia3, ten_dinh, tia2)
        lg_a = (
            "Vì $\\widehat{%s%s%s}$ là góc bẹt nên hai tia $%s%s$ và $%s%s$ đối nhau, do đó tia $%s%s$ nằm giữa hai tia $%s%s$ và $%s%s$."
            % (tia1, ten_dinh, tia2, ten_dinh, tia1, ten_dinh, tia2, ten_dinh, tia3, ten_dinh, tia1, ten_dinh, tia2)
        )
        
        da_b_d = "\\True Số đo góc $\\widehat{%s%s%s}$ bằng $90^\\circ$" % (tia3, ten_dinh, tia2)
        da_b_s = "Số đo góc $\\widehat{%s%s%s}$ bằng $180^\\circ$" % (tia3, ten_dinh, tia2)
        lg_b = (
            "Vì $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là hai góc kề bù nên $\\widehat{%s%s%s} + \\widehat{%s%s%s} = 180^\\circ \\Rightarrow \\widehat{%s%s%s} = 180^\\circ - 90^\\circ = 90^\\circ$."
            % (tia1, ten_dinh, tia3, tia3, ten_dinh, tia2, tia1, ten_dinh, tia3, tia3, ten_dinh, tia2, tia3, ten_dinh, tia2)
        )
        
        da_c_d = "\\True Tia $%s%s$ là tia phân giác của góc $\\widehat{%s%s%s}$" % (ten_dinh, tia3, tia1, ten_dinh, tia2)
        da_c_s = "Tia $%s%s$ không phải là tia phân giác của góc $\\widehat{%s%s%s}$ vì $\\widehat{%s%s%s}$ là góc bẹt" % (ten_dinh, tia3, tia1, ten_dinh, tia2, tia1, ten_dinh, tia2)
        lg_c = (
            "Vì tia $%s%s$ nằm giữa hai tia $%s%s$, $%s%s$ và $\\widehat{%s%s%s} = \\widehat{%s%s%s} = 90^\\circ$ nên tia $%s%s$ là tia phân giác của góc $\\widehat{%s%s%s}$."
            % (ten_dinh, tia3, ten_dinh, tia1, ten_dinh, tia2, tia1, ten_dinh, tia3, tia3, ten_dinh, tia2, ten_dinh, tia3, tia1, ten_dinh, tia2)
        )
        
        da_d_d = "\\True Đường thẳng chứa tia $%s%s$ vuông góc với đường thẳng $%s%s$" % (ten_dinh, tia3, tia1, tia2)
        da_d_s = "Đường thẳng chứa tia $%s%s$ song song với đường thẳng $%s%s$" % (ten_dinh, tia3, tia1, tia2)
        lg_d = (
            "Đường thẳng chứa tia $%s%s$ cắt đường thẳng $%s%s$ tại $%s$ và tạo thành góc vuông $\\widehat{%s%s%s} = 90^\\circ$ nên hai đường thẳng đó vuông góc với nhau."
            % (ten_dinh, tia3, tia1, tia2, ten_dinh, tia1, ten_dinh, tia3)
        )
        
        while True:
            chon_a = random.choice([da_a_d, da_a_s])
            chon_b = random.choice([da_b_d, da_b_s])
            chon_c = random.choice([da_c_d, da_c_s])
            chon_d = random.choice([da_d_d, da_d_s])
            if 1 <= sum("\\True" in x for x in [chon_a, chon_b, chon_c, chon_d]) <= 3:
                break

    content = (
        "\\begin{minipage}{\\textwidth}\n"
        "\\begin{ex}\n" +
        str(noidungcauhoi) + "\n"
        "\\choiceTFn\n"
        "{" + str(chon_a) + "}\n"
        "{" + str(chon_b) + "}\n"
        "{" + str(chon_c) + "}\n"
        "{" + str(chon_d) + "}\n"
        "\\loigiai{\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item " + str(lg_a) + "\n"
        "\\item " + str(lg_b) + "\n"
        "\\item " + str(lg_c) + "\n"
        "\\item " + str(lg_d) + "\n"
        "\\end{enumEX}}\n"
        "\\end{ex}\n\\end{minipage}\n\n"
    )
    return content
