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

def bt_dang15_p2_b1_c3_hh7(self):
    # Dạng 15: Khám phá số cặp góc đối đỉnh của n đường thẳng đồng quy
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        n = random.choice([3, 4, 5])
        so_cap = n * (n - 1)
        so_goc_nho = 2 * n
        goc_deu = 360 // so_goc_nho
        goc_gap_doi = 2 * goc_deu
        
        noidungcauhoi = (
            "Trên một mặt phẳng, vẽ $%s$ đường thẳng phân biệt cùng đi qua điểm $O$."
            % n
        )
        
        da_a_d = "\\True Tại điểm $O$ tạo thành tất cả $%s$ cặp góc đối đỉnh (không kể góc bẹt)" % so_cap
        da_a_s = "Tại điểm $O$ tạo thành tất cả $%s$ cặp góc đối đỉnh (không kể góc bẹt)" % n
        lg_a = (
            "Mỗi cặp đường thẳng cắt nhau tại $O$ tạo thành $2$ cặp góc đối đỉnh (không kể góc bẹt). Với $%s$ đường thẳng phân biệt đồng quy, số cặp đường thẳng là $\\dfrac{%s \\cdot (%s - 1)}{2} = %s$ cặp. Vậy có tất cả $%s \\cdot 2 = %s$ cặp góc đối đỉnh (không kể góc bẹt)."
            % (n, n, n, so_cap // 2, so_cap // 2, so_cap)
        )
        
        da_b_d = "\\True Không thể xảy ra trường hợp cả $%s$ góc không kề nhau tạo bởi các tia chung gốc $O$ đều lớn hơn $%s^\\circ$" % (so_goc_nho, goc_deu)
        da_b_s = "Có thể xảy ra trường hợp cả $%s$ góc không kề nhau tạo bởi các tia chung gốc $O$ đều lớn hơn $%s^\\circ$" % (so_goc_nho, goc_deu)
        lg_b = (
            "Tổng số đo của cả $%s$ góc không kề nhau xung quanh điểm $O$ luôn bằng $360^\\circ$. Nếu cả $%s$ góc đều lớn hơn $%s^\\circ$ thì tổng của chúng lớn hơn $%s \\cdot %s^\\circ = 360^\\circ$ (vô lí)."
            % (so_goc_nho, so_goc_nho, goc_deu, so_goc_nho, goc_deu)
        )
        
        da_c_d = "\\True Nếu $%s$ đường thẳng này chia mặt phẳng quanh $O$ thành $%s$ góc bằng nhau đôi một thì mỗi góc có số đo là $%s^\\circ$" % (n, so_goc_nho, goc_deu)
        da_c_s = "Nếu $%s$ đường thẳng này chia mặt phẳng quanh $O$ thành $%s$ góc bằng nhau đôi một thì mỗi góc có số đo là $%s^\\circ$" % (n, so_goc_nho, goc_gap_doi)
        lg_c = (
            "Khi $%s$ góc xung quanh điểm $O$ bằng nhau đôi một thì mỗi góc có số đo là: $\\dfrac{360^\\circ}{%s} = %s^\\circ$."
            % (so_goc_nho, so_goc_nho, goc_deu)
        )
        
        da_d_d = "\\True Trong trường hợp các góc xung quanh $O$ bằng nhau đôi một, mỗi tia gốc $O$ đều là tia phân giác của một góc có số đo bằng $%s^\\circ$" % goc_gap_doi
        da_d_s = "Trong trường hợp các góc xung quanh $O$ bằng nhau đôi một, không có tia gốc $O$ nào là tia phân giác của góc tạo bởi hai tia khác"
        lg_d = (
            "Mỗi tia gốc $O$ đều nằm giữa hai tia kề bên nó và tạo với hai tia này hai góc kề nhau bằng nhau, mỗi góc bằng $%s^\\circ$, nên tia đó là tia phân giác của góc tạo bởi hai tia kề bên có số đo là $%s^\\circ + %s^\\circ = %s^\\circ$."
            % (goc_deu, goc_deu, goc_deu, goc_gap_doi)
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
